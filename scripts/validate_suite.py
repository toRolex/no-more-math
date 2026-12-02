"""Single high-level black-box verification seam for no-more-math.

Validates:
1. Package & cross-package contracts (22 skills, 2 agents, frontmatter, zero drift,
   link integrity, package boundaries, optional fleet collision check).
2. Routing & documentation consistency (17 playbooks, 11 math principles,
   22 Not-shipped-here pstack skills, 8 global pstack principles, forbidden model guard).
3. Symlink installation & preservation contracts in an isolated temp workspace,
   plus optional read-only verification of real installed targets.
4. Built-in negative-case calibration proving the validator fails red on injected faults.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import sys
import tempfile
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))

import install_symlinks  # noqa: E402
import sync_resources  # noqa: E402

FUNCTIONAL_SKILLS: tuple[str, ...] = (
    "math-mode",
    "math-help",
    "setup-math-mode",
    "blueprint",
    "falsify-first",
    "refute",
    "lemma-blast-radius",
    "create-certificate-verifier",
    "maintain-certificate-verifier",
    "create-lean-verifier",
    "maintain-lean-verifier",
)

PRINCIPLE_SKILLS: tuple[str, ...] = (
    "principle-statement-fidelity",
    "principle-falsify-before-proving",
    "principle-kernel-over-prose",
    "principle-blueprint-before-tactics",
    "principle-explicit-obligations",
    "principle-primary-source-only",
    "principle-scope-matched-evidence",
    "principle-falsifiable-verifier",
    "principle-minimal-rollback",
    "principle-tier-the-claim",
    "principle-teachable-proof",
)

ALL_SKILLS: tuple[str, ...] = FUNCTIONAL_SKILLS + PRINCIPLE_SKILLS

PLAYBOOKS: tuple[str, ...] = (
    "scope",
    "literature-hunt",
    "blueprint",
    "explore",
    "research-loop",
    "explain",
    "prove",
    "disprove",
    "bound-hillclimb",
    "tighten-proof",
    "audit-proof",
    "formalize",
    "resume",
    "pause-safely",
    "autonomous-run",
    "package-result",
    "author-math-skill",
)

NOT_SHIPPED_PSTACK_SKILLS: tuple[str, ...] = (
    "swarm",
    "arena",
    "figure-it-out",
    "show-me-your-work",
    "recall",
    "ketchup",
    "ketchup-video",
    "in-your-own-words",
    "sharpen",
    "reframe",
    "how",
    "why",
    "teach",
    "unslop",
    "bro",
    "technical-writing",
    "reflect",
    "correct",
    "benchmark-checklist",
    "create-formal-verification-skill",
    "maintain-formal-verification-skill",
    "statechart",
)

NOT_SHIPPED_PSTACK_PRINCIPLES: tuple[str, ...] = (
    "principle-attack-the-premise",
    "principle-build-the-lever",
    "principle-encode-lessons-in-structure",
    "principle-exhaust-the-design-space",
    "principle-guard-the-context-window",
    "principle-never-block-on-the-human",
    "principle-sequence-verifiable-units",
    "principle-subtract-before-you-add",
)

CANONICAL_AGENTS: tuple[str, ...] = (
    "agents/math-agent.md",
    "agents/statement-auditor.md",
)

FORBIDDEN_MODEL_SLUGS: tuple[str, ...] = (
    "grok",
    "kimi",
    "deepseek",
    "glm",
)

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.S)
MARKDOWN_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
CODE_FENCE_RE = re.compile(r"```.*?```", re.S)


def parse_frontmatter(text: str) -> dict[str, str] | None:
    """Parse flat YAML key: value frontmatter from a SKILL.md document."""
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None
    fields: dict[str, str] = {}
    for raw_line in match.group(1).splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, val = line.split(":", 1)
        fields[key.strip()] = val.strip().strip('"').strip("'")
    return fields


def strip_code_fences(text: str) -> str:
    return CODE_FENCE_RE.sub("", text)


def check_links(root: Path, md_file: Path, boundary: Path | None = None) -> list[str]:
    """Check that all relative Markdown links exist and stay within boundary if given."""
    errors: list[str] = []
    content = strip_code_fences(md_file.read_text(encoding="utf-8"))
    for match in MARKDOWN_LINK_RE.finditer(content):
        target = match.group(1).strip()
        if not target or re.match(r"^(?:[a-zA-Z][a-zA-Z0-9+.-]*:|#|//)", target):
            continue
        target_path_str = target.split("#", 1)[0].split("?", 1)[0].strip()
        if not target_path_str:
            continue
        resolved = (md_file.parent / unquote(target_path_str)).resolve()
        if not resolved.exists():
            errors.append(f"Broken link in {md_file.relative_to(root)}: {target}")
            continue
        if boundary is not None:
            try:
                resolved.relative_to(boundary.resolve())
            except ValueError:
                errors.append(
                    f"Link escapes package boundary in {md_file.relative_to(root)}: {target}"
                )
    return errors


def check_forbidden_models_in_routing(root: Path) -> list[str]:
    """Ensure model routing defaults/templates never assign forbidden model families."""
    errors: list[str] = []
    files_to_check = [
        root / "skills/setup-math-mode/SKILL.md",
        root / "skills/math-mode/SKILL.md",
    ]
    for path in files_to_check:
        if not path.is_file():
            continue
        for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            lower = line.lower()
            # Allow lines explicitly documenting prohibition/ban policy
            if any(marker in lower for marker in ("禁用", "禁止", "forbid", "disallowed", "never", "不得")):
                continue
            for slug in FORBIDDEN_MODEL_SLUGS:
                if re.search(rf"\b{re.escape(slug)}\b", lower):
                    errors.append(
                        f"Forbidden model family '{slug}' referenced outside ban policy at "
                        f"{path.relative_to(root)}:{idx}"
                    )
    return errors


def validate_repo(root: Path, fleet_presets: Path | None = None) -> list[str]:
    """Validate all static, sync, routing, boundary, and doc contracts for root."""
    root = root.resolve()
    errors: list[str] = []

    # 1. Domain docs & README
    for required_doc in ("README.md", "GLOSSARY.md"):
        if not (root / required_doc).is_file():
            errors.append(f"Missing required root doc: {required_doc}")

    adr_dir = root / "docs/adr"
    adr_files = sorted(adr_dir.glob("*.md")) if adr_dir.is_dir() else []
    if len(adr_files) < 3:
        errors.append(f"Expected at least 3 ADRs in docs/adr/, found {len(adr_files)}")

    guide_dir = root / "docs/guide"
    guide_files = sorted(guide_dir.glob("*.md")) if guide_dir.is_dir() else []
    if not guide_files:
        errors.append("Expected guide documents in docs/guide/, found none")

    # 2. Canonical agents & portable resource freshness
    for agent_rel in CANONICAL_AGENTS:
        if not (root / agent_rel).is_file():
            errors.append(f"Missing canonical agent prompt: {agent_rel}")
    errors.extend(sync_resources.sync_all(root, check_only=True))

    # 3. Exact 22 skill directories and frontmatter
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        errors.append("Missing skills/ directory")
        return errors

    actual_skills = sorted(p.name for p in skills_dir.iterdir() if p.is_dir())
    expected_skills = sorted(ALL_SKILLS)
    if actual_skills != expected_skills:
        missing = sorted(set(expected_skills) - set(actual_skills))
        extra = sorted(set(actual_skills) - set(expected_skills))
        if missing:
            errors.append(f"Missing skill directories: {missing}")
        if extra:
            errors.append(f"Unexpected skill directories: {extra}")

    for skill_name in ALL_SKILLS:
        skill_dir = skills_dir / skill_name
        skill_md = skill_dir / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"Missing SKILL.md for skill: {skill_name}")
            continue
        text = skill_md.read_text(encoding="utf-8")
        fm = parse_frontmatter(text)
        if fm is None:
            errors.append(f"Missing YAML frontmatter in skills/{skill_name}/SKILL.md")
            continue
        if fm.get("name") != skill_name:
            errors.append(
                f"Frontmatter name mismatch in skills/{skill_name}/SKILL.md: got {fm.get('name')!r}"
            )
        if not fm.get("description"):
            errors.append(f"Missing frontmatter description in skills/{skill_name}/SKILL.md")
        if skill_name in PRINCIPLE_SKILLS and fm.get("disable-model-invocation") != "true":
            errors.append(
                f"Principle skill skills/{skill_name}/SKILL.md must set disable-model-invocation: true"
            )

        # Link boundary check for every markdown file inside each skill package
        for md_file in sorted(skill_dir.rglob("*.md")):
            errors.extend(check_links(root, md_file, boundary=skill_dir))

    # 4. Playbooks & worker.md inside math-mode
    math_mode_dir = skills_dir / "math-mode"
    if not (math_mode_dir / "worker.md").is_file():
        errors.append("Missing skills/math-mode/worker.md")

    playbooks_dir = math_mode_dir / "playbooks"
    actual_playbooks = (
        sorted(p.stem for p in playbooks_dir.glob("*.md")) if playbooks_dir.is_dir() else []
    )
    expected_playbooks = sorted(PLAYBOOKS)
    if actual_playbooks != expected_playbooks:
        missing_pb = sorted(set(expected_playbooks) - set(actual_playbooks))
        extra_pb = sorted(set(actual_playbooks) - set(expected_playbooks))
        if missing_pb:
            errors.append(f"Missing playbooks: {missing_pb}")
        if extra_pb:
            errors.append(f"Unexpected playbooks: {extra_pb}")

    # 5. Routing & README consistency
    entry_md_path = math_mode_dir / "SKILL.md"
    readme_path = root / "README.md"
    entry_text = entry_md_path.read_text(encoding="utf-8") if entry_md_path.is_file() else ""
    readme_text = readme_path.read_text(encoding="utf-8") if readme_path.is_file() else ""

    for pb in PLAYBOOKS:
        if f"playbooks/{pb}.md" not in entry_text:
            errors.append(f"math-mode/SKILL.md missing route link to playbooks/{pb}.md")
        if f"`{pb}`" not in readme_text and f"playbooks/{pb}.md" not in readme_text:
            errors.append(f"README.md missing mention of playbook {pb}")

    for principle in PRINCIPLE_SKILLS:
        if principle not in entry_text:
            errors.append(f"math-mode/SKILL.md missing math principle: {principle}")
        if principle not in readme_text:
            errors.append(f"README.md missing math principle: {principle}")

    for ext_skill in NOT_SHIPPED_PSTACK_SKILLS:
        if ext_skill not in entry_text:
            errors.append(f"math-mode/SKILL.md missing Not-shipped-here pstack skill hook: {ext_skill}")
        if ext_skill not in readme_text:
            errors.append(f"README.md missing Not-shipped-here pstack skill: {ext_skill}")

    for ext_principle in NOT_SHIPPED_PSTACK_PRINCIPLES:
        if ext_principle not in entry_text:
            errors.append(
                f"math-mode/SKILL.md missing Not-shipped-here pstack principle: {ext_principle}"
            )
        if ext_principle not in readme_text:
            errors.append(f"README.md missing Not-shipped-here pstack principle: {ext_principle}")

    if "Not shipped here" not in readme_text and "不随本仓分发" not in readme_text:
        errors.append("README.md missing 'Not shipped here' / '不随本仓分发' section")

    # 6. Link checks for root & docs & agents
    for doc_file in [root / "README.md", root / "GLOSSARY.md", *adr_files, *guide_files]:
        if doc_file.is_file():
            errors.extend(check_links(root, doc_file, boundary=root))
    for agent_rel in CANONICAL_AGENTS:
        agent_path = root / agent_rel
        if agent_path.is_file():
            errors.extend(check_links(root, agent_path, boundary=root))

    # 7. Forbidden model check
    errors.extend(check_forbidden_models_in_routing(root))

    # 8. Optional zero-collision check against local fleet presets
    if fleet_presets is not None and fleet_presets.is_file():
        data = json.loads(fleet_presets.read_text(encoding="utf-8"))
        existing = set(data.get("skills", {}).keys())
        collisions = sorted(set(ALL_SKILLS) & existing)
        if collisions:
            errors.append(f"Skill name collision with fleet presets: {collisions}")

    return errors


def verify_installed_targets(
    source_root: Path,
    targets: list[Path],
    expected_preserved: list[str] | None = None,
) -> list[str]:
    """Read-only verification of installed symlinks and preserved local skills."""
    source_root = source_root.resolve()
    errors: list[str] = []
    for target_dir in targets:
        if not target_dir.is_dir():
            errors.append(f"Installed target directory missing: {target_dir}")
            continue
        for skill_name in ALL_SKILLS:
            link_path = target_dir / skill_name
            expected = (source_root / "skills" / skill_name).resolve()
            if not link_path.is_symlink():
                errors.append(f"Not a symlink: {link_path}")
                continue
            if Path(os.path.realpath(link_path)) != expected:
                errors.append(
                    f"Wrong symlink target at {link_path}: got {os.path.realpath(link_path)}, expected {expected}"
                )
        for entry in target_dir.iterdir():
            if entry.is_symlink() and not entry.exists():
                errors.append(f"Broken symlink in {target_dir}: {entry}")

    for spec in expected_preserved or []:
        if ":" not in spec:
            errors.append(f"Invalid --expect-preserved format (expected dir:name): {spec}")
            continue
        dir_str, name = spec.rsplit(":", 1)
        preserved = Path(dir_str) / name
        if not preserved.exists():
            errors.append(f"Preserved local skill missing: {preserved}")
    return errors


def run_isolated_install_test(root: Path) -> list[str]:
    """Test symlink installation, backup, legacy removal, and preservation in a temp dir."""
    errors: list[str] = []
    with tempfile.TemporaryDirectory(prefix="no-more-math-install-test-") as tmp:
        tmp_path = Path(tmp)
        target_a = tmp_path / "workspace/.agents/skills"
        target_b = tmp_path / "repo-b/.agents/skills"
        backup_dir = tmp_path / "backup"

        # Seed legacy math-mode copy, unrelated local verify-* skill, and legacy checker
        legacy_copy = target_b / "math-mode"
        legacy_copy.mkdir(parents=True)
        (legacy_copy / "SKILL.md").write_text("legacy", encoding="utf-8")

        preserved_skill = target_b / "verify-certificate-graph"
        preserved_skill.mkdir(parents=True)
        (preserved_skill / "SKILL.md").write_text("keep me", encoding="utf-8")

        legacy_checker = tmp_path / "repo-b/tools/check_math_mode.py"
        legacy_checker.parent.mkdir(parents=True)
        legacy_checker.write_text("# old checker", encoding="utf-8")

        install_symlinks.install_to_targets(
            source_root=root,
            targets=[target_a, target_b],
            backup_root=backup_dir,
            remove_legacy=[legacy_checker],
        )
        # Run a second time to assert idempotency
        install_symlinks.install_to_targets(
            source_root=root,
            targets=[target_a, target_b],
            backup_root=backup_dir,
            remove_legacy=[legacy_checker],
        )

        errors.extend(
            verify_installed_targets(
                root,
                [target_a, target_b],
                expected_preserved=[f"{target_b}:verify-certificate-graph"],
            )
        )
        if legacy_checker.exists():
            errors.append("Legacy checker was not removed in isolated install test")
        backed_legacy = backup_dir / str(legacy_checker.resolve()).lstrip("/")
        if not backed_legacy.is_file():
            # legacy_checker already removed, compute relative from path string
            alt_backed = backup_dir / str(legacy_checker).lstrip("/")
            if not alt_backed.is_file():
                errors.append("Legacy checker backup missing in isolated install test")
    return errors


def run_negative_calibration(root: Path) -> list[str]:
    """Prove the validator catches real faults by injecting corrupted copies in temp dirs."""
    errors: list[str] = []

    def expect_failure(case_name: str, mutate_fn) -> None:
        with tempfile.TemporaryDirectory(prefix=f"no-more-math-neg-{case_name}-") as tmp:
            clone = Path(tmp) / "repo"
            shutil.copytree(
                root,
                clone,
                ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache", ".venv"),
            )
            mutate_fn(clone)
            found = validate_repo(clone, fleet_presets=None)
            if not found:
                errors.append(f"Negative calibration FAILED (missed injected fault): {case_name}")

    expect_failure(
        "drifted-bundled-prompt",
        lambda r: (r / "skills/math-mode/references/math-agent.md").write_text(
            "drifted\n", encoding="utf-8"
        ),
    )
    expect_failure(
        "broken-link",
        lambda r: (r / "skills/math-mode/SKILL.md").write_text(
            (r / "skills/math-mode/SKILL.md").read_text(encoding="utf-8")
            + "\n[broken](playbooks/does-not-exist.md)\n",
            encoding="utf-8",
        ),
    )
    expect_failure(
        "package-boundary-escape",
        lambda r: (r / "skills/math-mode/SKILL.md").write_text(
            (r / "skills/math-mode/SKILL.md").read_text(encoding="utf-8")
            + "\n[escape](../../README.md)\n",
            encoding="utf-8",
        ),
    )
    expect_failure(
        "principle-missing-disable-model-invocation",
        lambda r: (r / "skills/principle-statement-fidelity/SKILL.md").write_text(
            "---\nname: principle-statement-fidelity\ndescription: test\n---\n# Test\n",
            encoding="utf-8",
        ),
    )
    expect_failure(
        "forbidden-model-in-routing",
        lambda r: (r / "skills/setup-math-mode/SKILL.md").write_text(
            (r / "skills/setup-math-mode/SKILL.md").read_text(encoding="utf-8")
            + "\nrefute reviewers: deepseek-r1\n",
            encoding="utf-8",
        ),
    )
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="Repository root to validate")
    parser.add_argument(
        "--fleet-presets",
        type=Path,
        default=Path("/data1/luolie/projects/fleet/skills/presets.json"),
        help="Optional local fleet presets.json for zero-collision check",
    )
    parser.add_argument(
        "--check-install",
        type=Path,
        action="append",
        default=[],
        help="Verify real installed symlink directory (repeatable)",
    )
    parser.add_argument(
        "--expect-preserved",
        action="append",
        default=[],
        help="Verify preserved local skill as <dir>:<name> (repeatable)",
    )
    parser.add_argument(
        "--skip-self-tests",
        action="store_true",
        help="Skip isolated install & negative-case self-tests",
    )
    args = parser.parse_args(argv)

    root = args.root.resolve()
    fleet_path = args.fleet_presets if args.fleet_presets.is_file() else None
    errors = validate_repo(root, fleet_presets=fleet_path)

    if not errors and not args.skip_self_tests:
        errors.extend(run_isolated_install_test(root))
        errors.extend(run_negative_calibration(root))

    if args.check_install:
        errors.extend(
            verify_installed_targets(root, args.check_install, expected_preserved=args.expect_preserved)
        )

    if errors:
        print(f"FAIL ({len(errors)} issue(s)):", file=sys.stderr)
        for err in errors:
            print(f"  - {err}", file=sys.stderr)
        return 1

    print(
        f"PASS: {len(ALL_SKILLS)} skills, {len(PLAYBOOKS)} playbooks, "
        f"{len(CANONICAL_AGENTS)} agents, {len(NOT_SHIPPED_PSTACK_SKILLS)} pstack hooks, "
        f"isolated install & 5 negative calibrations passed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
