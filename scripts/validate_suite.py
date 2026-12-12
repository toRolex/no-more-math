"""Single high-level black-box verification seam for no-more-math.

Validates:
1. Package & cross-package contracts (22 skills, 2 agents, strict frontmatter, zero drift,
   inline + reference link integrity, package boundaries, optional fleet collision check).
2. Routing consistency in math-mode/SKILL.md (17 playbooks, 11 math principles,
   22 Not-shipped-here pstack skills, 8 global pstack principles, forbidden model guard).
3. Symlink installation, safety guards, backup & preservation contracts in an isolated
   temp workspace, plus optional read-only verification of real installed targets.
4. Built-in negative-case calibration asserting each injected fault triggers
   its specific expected error.
"""

from __future__ import annotations

import argparse
import hashlib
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
# The suite ships policy-only sidecars. Keep their canonical form dependency-free.
EXPLICIT_CODEX_POLICY = "policy:\n  allow_implicit_invocation: false\n"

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
FRONTMATTER_KEY_RE = re.compile(r"^[A-Za-z0-9_-]+\s*:\s*(.*)$")
INLINE_LINK_RE = re.compile(r"!?\[[^\]]*\]\(([^)]+)\)")
REF_LINK_DEF_RE = re.compile(r"^\s*\[[^\]]+\]:\s*<?([^>\s]+)>?", re.M)
CODE_FENCE_RE = re.compile(r"```.*?```", re.S)
ROLE_ASSIGNMENT_RE = re.compile(r"^\s*[A-Za-z0-9_,/\- ]+\s*:\s*.+$")


def _parse_quoted_yaml_scalar(key: str, val_clean: str, lineno: int) -> tuple[str | None, str | None]:
    """Parse a single- or double-quoted YAML scalar, rejecting trailing tokens like '\"A\" \"B\"'."""
    quote = val_clean[0]
    i = 1
    chars: list[str] = []
    n = len(val_clean)
    while i < n:
        ch = val_clean[i]
        if quote == '"':
            if ch == "\\" and i + 1 < n:
                chars.append(val_clean[i + 1])
                i += 2
                continue
            if ch == '"':
                if i != n - 1:
                    return None, f"trailing content after closing quote for {key!r} at line {lineno}"
                return "".join(chars), None
        else:
            if ch == "'":
                if i + 1 < n and val_clean[i + 1] == "'":
                    chars.append("'")
                    i += 2
                    continue
                if i != n - 1:
                    return None, f"trailing content after closing quote for {key!r} at line {lineno}"
                return "".join(chars), None
        chars.append(ch)
        i += 1
    return None, f"unclosed quote in frontmatter key {key!r} at line {lineno}"


def _validate_yaml_scalar(key: str, raw_val: str, lineno: int) -> tuple[str | None, bool, str | None]:
    """Validate a flat YAML scalar value, returning (value, is_quoted, error)."""
    val_clean = raw_val.strip()
    if not val_clean:
        return "", False, None
    if val_clean[0] in ('"', "'"):
        parsed, err = _parse_quoted_yaml_scalar(key, val_clean, lineno)
        return parsed, True, err
    if val_clean[0] in "[{}>|&*!%@`":
        return None, False, f"unsupported YAML indicator in plain scalar for {key!r} at line {lineno}"
    if ": " in val_clean or val_clean.endswith(":"):
        return (
            None,
            False,
            f"unquoted colon in YAML plain scalar for {key!r} at line {lineno}: {val_clean!r}",
        )
    if " #" in val_clean:
        return None, False, f"unquoted inline comment marker in {key!r} at line {lineno}"
    return val_clean, False, None


def parse_frontmatter(text: str) -> tuple[dict[str, str | bool] | None, str | None]:
    """Parse and strictly validate flat YAML frontmatter from a SKILL.md document."""
    match = FRONTMATTER_RE.match(text)
    if not match:
        return None, "missing or unclosed YAML frontmatter block"
    fields: dict[str, str | bool] = {}
    for lineno, raw_line in enumerate(match.group(1).splitlines(), start=2):
        if not raw_line.strip() or raw_line.lstrip().startswith("#"):
            continue
        if raw_line[0].isspace():
            return None, f"unsupported indented/nested YAML line at line {lineno}"
        key_match = FRONTMATTER_KEY_RE.match(raw_line)
        if not key_match:
            return None, f"malformed YAML frontmatter entry at line {lineno}: {raw_line!r}"
        key, val = raw_line.split(":", 1)
        key_clean = key.strip()
        if key_clean in fields:
            return None, f"duplicate key {key_clean!r} at line {lineno}, keep one definition"
        parsed_val, is_quoted, val_err = _validate_yaml_scalar(key_clean, val, lineno)
        if val_err or parsed_val is None:
            return None, val_err
        if key_clean == "disable-model-invocation":
            if is_quoted or parsed_val not in ("true", "false"):
                return (
                    None,
                    f"disable-model-invocation must be an unquoted YAML boolean true/false at line {lineno}",
                )
            fields[key_clean] = parsed_val == "true"
        else:
            fields[key_clean] = parsed_val
    return fields, None


def extract_section(text: str, heading_prefix: str) -> str:
    """Extract the body of a level-2 Markdown section whose heading starts with heading_prefix."""
    lines = text.splitlines()
    start_idx: int | None = None
    for idx, line in enumerate(lines):
        if line.startswith("## ") and heading_prefix in line:
            start_idx = idx + 1
            break
    if start_idx is None:
        return ""
    end_idx = len(lines)
    for idx in range(start_idx, len(lines)):
        if lines[idx].startswith("## "):
            end_idx = idx
            break
    return "\n".join(lines[start_idx:end_idx])


def extract_backtick_tokens(text: str) -> set[str]:
    """Extract exact single-backticked inline code tokens from a Markdown section."""
    return set(re.findall(r"`([A-Za-z0-9_-]+)`", strip_code_fences(text)))


def strip_code_fences(text: str) -> str:
    return CODE_FENCE_RE.sub("", text)


def check_links(root: Path, md_file: Path, boundary: Path | None = None) -> list[str]:
    """Check inline and reference-style relative Markdown links stay valid and inside boundary."""
    errors: list[str] = []
    content = strip_code_fences(md_file.read_text(encoding="utf-8"))
    targets = [m.group(1).strip() for m in INLINE_LINK_RE.finditer(content)]
    targets.extend(m.group(1).strip() for m in REF_LINK_DEF_RE.finditer(content))
    for target in targets:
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
    """Ensure skills and agents never assign forbidden model families as defaults or fallbacks."""
    errors: list[str] = []
    scan_files: list[Path] = []
    if (root / "skills").is_dir():
        scan_files.extend(sorted((root / "skills").rglob("*.md")))
    if (root / "agents").is_dir():
        scan_files.extend(sorted((root / "agents").rglob("*.md")))

    for path in scan_files:
        for idx, line in enumerate(path.read_text(encoding="utf-8").splitlines(), start=1):
            lower = line.lower()
            is_role_assignment = bool(ROLE_ASSIGNMENT_RE.match(line)) and not line.lstrip().startswith(
                ("#", "-", "*", ">")
            )
            has_ban_marker = any(
                marker in lower for marker in ("禁用", "禁止", "forbid", "disallowed", "never", "不得", "严禁")
            )
            if has_ban_marker and not is_role_assignment:
                continue
            for slug in FORBIDDEN_MODEL_SLUGS:
                if re.search(rf"\b{re.escape(slug)}\b", lower):
                    errors.append(
                        f"Forbidden model family '{slug}' referenced in routing/prompt at "
                        f"{path.relative_to(root)}:{idx}"
                    )
    return errors


def validate_repo(root: Path, fleet_presets: Path | None = None) -> list[str]:
    """Validate all static, sync, routing, boundary, and doc contracts for root."""
    root = root.resolve()
    errors: list[str] = []

    # 1. Domain docs & README
    for required_doc in ("AGENTS.md", "README.md", "GLOSSARY.md"):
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

    # 3. Exact 22 skill directories and strict frontmatter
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
        fm, fm_err = parse_frontmatter(text)
        if fm_err or fm is None:
            errors.append(f"Invalid YAML frontmatter in skills/{skill_name}/SKILL.md: {fm_err}")
            continue
        if fm.get("name") != skill_name:
            errors.append(
                f"Frontmatter name mismatch in skills/{skill_name}/SKILL.md: got {fm.get('name')!r}"
            )
        if not fm.get("description"):
            errors.append(f"Missing frontmatter description in skills/{skill_name}/SKILL.md")
        policy = skill_dir / "agents/openai.yaml"
        if skill_name in {"math-mode", "setup-math-mode"}:
            if fm.get("disable-model-invocation") is True or policy.exists():
                errors.append(
                    f"{skill_name} must retain default implicit invocation on both clients"
                )
        else:
            if fm.get("disable-model-invocation") is not True:
                errors.append(f"{skill_name} must set disable-model-invocation: true")
            if not policy.is_file() or policy.read_text(encoding="utf-8") != EXPLICIT_CODEX_POLICY:
                errors.append(f"{skill_name} must ship the explicit-only Codex policy")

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

    # 5. Routing consistency in math-mode/SKILL.md
    entry_md_path = math_mode_dir / "SKILL.md"
    entry_text = entry_md_path.read_text(encoding="utf-8") if entry_md_path.is_file() else ""

    entry_triggers_tokens = extract_backtick_tokens(extract_section(entry_text, "Non-negotiables"))
    entry_principles_tokens = extract_backtick_tokens(extract_section(entry_text, "Principles"))

    for companion in FUNCTIONAL_SKILLS:
        if companion != "math-mode" and companion not in entry_triggers_tokens:
            errors.append(f"Add `{companion}` to math-mode Non-negotiables")

    routes = strip_code_fences(extract_section(entry_text, "Playbooks"))
    routes = re.sub(r"`[^`\n]*`", "", routes)
    targets = {
        match[1].removeprefix("./")
        for match in INLINE_LINK_RE.finditer(routes)
        if not match[0].startswith("!")
    }
    for pb in PLAYBOOKS:
        if f"playbooks/{pb}.md" not in targets:
            errors.append(f"math-mode/SKILL.md missing route link to playbooks/{pb}.md")

    for principle in PRINCIPLE_SKILLS:
        if principle not in entry_principles_tokens:
            errors.append(f"math-mode/SKILL.md missing math principle: {principle}")

    for ext_skill in NOT_SHIPPED_PSTACK_SKILLS:
        if ext_skill not in entry_triggers_tokens:
            errors.append(f"math-mode/SKILL.md missing Not-shipped-here pstack skill hook: {ext_skill}")

    for ext_principle in NOT_SHIPPED_PSTACK_PRINCIPLES:
        if ext_principle not in entry_principles_tokens:
            errors.append(
                f"math-mode/SKILL.md missing Not-shipped-here pstack principle: {ext_principle}"
            )

    # 6. Link checks for root & docs & agents
    for doc_file in [
        root / "AGENTS.md", root / "README.md", root / "GLOSSARY.md",
        *adr_files, *guide_files, *(root / "docs/agents").glob("*.md"),
    ]:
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
    """Read-only verification of direct absolute symlinks and preserved local skills."""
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
            raw_target = Path(os.readlink(link_path))
            if not raw_target.is_absolute():
                errors.append(
                    f"Relative symlink forbidden at {link_path}: raw target {raw_target}"
                )
                continue
            if raw_target != expected or Path(os.path.realpath(link_path)) != expected:
                errors.append(
                    f"Wrong symlink target at {link_path}: raw={raw_target}, "
                    f"real={os.path.realpath(link_path)}, expected={expected}"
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
    """Test symlink installation, safety guards, chained-link rewrite, backup & preservation."""
    errors: list[str] = []
    with tempfile.TemporaryDirectory(prefix="no-more-math-install-test-") as tmp:
        tmp_path = Path(tmp)
        target_a = tmp_path / "workspace/.agents/skills"
        target_b = tmp_path / "repo-b/.agents/skills"
        target_c = tmp_path / "workspace/.claude/skills"
        backup_dir = tmp_path / "backup"

        # Seed legacy math-mode copy, chained relative symlink, local verify-* skill, and legacy checker
        legacy_copy = target_b / "math-mode"
        legacy_copy.mkdir(parents=True)
        (legacy_copy / "SKILL.md").write_text("legacy", encoding="utf-8")

        target_c.mkdir(parents=True)
        os.symlink("../../.agents/skills/math-mode", target_c / "math-mode")

        preserved_skill = target_b / "verify-certificate-graph"
        preserved_skill.mkdir(parents=True)
        (preserved_skill / "SKILL.md").write_text("keep me", encoding="utf-8")

        legacy_checker = tmp_path / "repo-b/tools/check_math_mode.py"
        legacy_checker.parent.mkdir(parents=True)
        legacy_checker.write_text("# old checker", encoding="utf-8")

        # Safety guard 1: refuse replacing existing entries without --backup-dir (zero partial writes)
        before_entries = sorted(p.name for p in target_b.iterdir())
        try:
            install_symlinks.install_to_targets(
                source_root=root, targets=[target_b], backup_root=None
            )
            errors.append("install_symlinks failed to block replacement without --backup-dir")
        except ValueError:
            after_entries = sorted(p.name for p in target_b.iterdir())
            if after_entries != before_entries:
                errors.append(
                    f"install_symlinks mutated target before refusing missing --backup-dir: "
                    f"before={before_entries}, after={after_entries}"
                )

        # Safety guard 2: refuse installing into canonical source skills/
        try:
            install_symlinks.install_to_targets(
                source_root=root, targets=[root / "skills"], backup_root=backup_dir
            )
            errors.append("install_symlinks failed to block target inside source skills/")
        except ValueError:
            pass

        # Safety guard 3: refuse --remove-legacy overlapping a planned symlink target (direct & via symlink alias)
        try:
            install_symlinks.install_to_targets(
                source_root=root,
                targets=[target_b],
                backup_root=backup_dir,
                remove_legacy=[target_b / "math-mode"],
            )
            errors.append("install_symlinks failed to block overlapping --remove-legacy target")
        except ValueError:
            pass

        alias_dir = tmp_path / "target-b-alias"
        os.symlink(target_b, alias_dir)
        canonical_skill_md = root / "skills/math-mode/SKILL.md"
        original_canonical_text = canonical_skill_md.read_text(encoding="utf-8")
        try:
            install_symlinks.install_to_targets(
                source_root=root,
                targets=[target_b],
                backup_root=backup_dir,
                remove_legacy=[alias_dir / "math-mode/SKILL.md"],
            )
            errors.append("install_symlinks failed to block alias-symlink --remove-legacy overlap")
        except ValueError:
            pass
        if not canonical_skill_md.is_file() or canonical_skill_md.read_text(encoding="utf-8") != original_canonical_text:
            errors.append("Canonical source SKILL.md was mutated during alias overlap guard test")

        # Safety guard 4: refuse a second --target nested under another target's planned symlink (zero writes)
        nested_parent = tmp_path / "nested-parent-target"
        try:
            install_symlinks.install_to_targets(
                source_root=root,
                targets=[nested_parent, nested_parent / "blueprint"],
                backup_root=None,
            )
            errors.append("install_symlinks failed to block nested --target under planned symlink")
        except ValueError:
            if nested_parent.exists():
                errors.append(
                    "install_symlinks mutated target before refusing nested --target overlap"
                )

        def _snapshot_tree(base: Path) -> list[tuple[str, str, str]]:
            """Snapshot every entry under base without following symlinks, including file SHA256."""
            snap: list[tuple[str, str, str]] = []
            for dirpath, dirnames, filenames in os.walk(base, followlinks=False):
                dirnames.sort()
                filenames.sort()
                for name in dirnames + filenames:
                    entry = Path(dirpath) / name
                    rel = str(entry.relative_to(base))
                    if entry.is_symlink():
                        snap.append((rel, "symlink", os.readlink(entry)))
                    elif entry.is_dir():
                        snap.append((rel, "dir", ""))
                    else:
                        digest = hashlib.sha256(entry.read_bytes()).hexdigest()
                        snap.append((rel, "file", digest))
            return sorted(snap)

        def expect_rejection(
            fixture: Path, source: Path, targets: list[Path], backup: Path | None, legacy: list[Path]
        ) -> None:
            before = _snapshot_tree(fixture)
            try:
                install_symlinks.install_to_targets(source, targets, backup, legacy)
            except ValueError:
                pass
            else:
                errors.append(f"{fixture.name}: installer accepted an unsafe path")
            if _snapshot_tree(fixture) != before:
                errors.append(f"{fixture.name}: rejecting an unsafe path changed the fixture")

        # Safety guard 5: refuse --target traversing a planned symlink via alias or '..' (isolated fixture + full tree snapshot)
        for case_label in ("alias", "dotdot"):
            case_dir = tmp_path / f"guard5-{case_label}"
            mock_source = case_dir / "mock-source"
            (mock_source / "skills/blueprint").mkdir(parents=True)
            (mock_source / "skills/blueprint/SKILL.md").write_text(
                "---\nname: blueprint\ndescription: mock\n---\n", encoding="utf-8"
            )
            alias_base = case_dir / "alias-target-base"
            alias_base.mkdir()
            old_dest = case_dir / "old-blueprint-dest/nested"
            old_dest.mkdir(parents=True)
            os.symlink(old_dest, alias_base / "blueprint")
            if case_label == "alias":
                second_target = case_dir / "alias-to-blueprint"
                os.symlink(alias_base / "blueprint", second_target)
            else:
                second_target = Path(f"{alias_base}/blueprint/../other")
            alias_backup = case_dir / "alias-backup"
            before_snap = _snapshot_tree(case_dir)
            blocked = False
            try:
                install_symlinks.install_to_targets(
                    source_root=mock_source,
                    targets=[alias_base, second_target],
                    backup_root=alias_backup,
                )
            except ValueError:
                blocked = True
            if not blocked:
                errors.append(
                    f"install_symlinks failed to block {case_label} --target traversing planned symlink"
                )
            if _snapshot_tree(case_dir) != before_snap:
                errors.append(f"install_symlinks mutated fixture tree during {case_label} guard")

        # Safety guard 6: refuse --remove-legacy deleting an intermediate directory/symlink required by --target
        guard6_dir = tmp_path / "guard6-legacy-breaks-target"
        guard6_source = guard6_dir / "mock-source"
        (guard6_source / "skills/blueprint").mkdir(parents=True)
        (guard6_source / "skills/blueprint/SKILL.md").write_text(
            "---\nname: blueprint\ndescription: mock\n---\n", encoding="utf-8"
        )
        old_dir = guard6_dir / "old"
        old_dir.mkdir()
        dest_dir = guard6_dir / "dest"
        dest_dir.mkdir()
        os.symlink(dest_dir, old_dir / "redirect")
        alias_to_old = guard6_dir / "alias"
        os.symlink(old_dir, alias_to_old)
        guard6_backup = guard6_dir / "backup"
        expect_rejection(
            guard6_dir, guard6_source, [alias_to_old / "redirect"], guard6_backup, [old_dir]
        )

        # Crossing an existing source directory does not remove anything inside it.
        checker = guard6_source / "old.py"
        checker.write_text("old checker", encoding="utf-8")
        source_before = _snapshot_tree(guard6_source / "skills")
        install_symlinks.install_to_targets(
            guard6_source, [dest_dir], guard6_backup, [guard6_source / "skills/../old.py"]
        )
        saved_checker = guard6_backup / checker.relative_to(checker.anchor)
        if checker.exists() or saved_checker.read_text(encoding="utf-8") != "old checker":
            errors.append("legacy checker outside the source was not backed up and removed")
        if _snapshot_tree(guard6_source / "skills") != source_before:
            errors.append("removing an external checker changed the source skills")

        # Safety guard 6b: refuse --remove-legacy deleting a plain directory traversed via '..' by --target
        guard6b_dir = tmp_path / "guard6b-plain-dir-dotdot"
        guard6b_source = guard6b_dir / "mock-source"
        (guard6b_source / "skills/blueprint").mkdir(parents=True)
        (guard6b_source / "skills/blueprint/SKILL.md").write_text(
            "---\nname: blueprint\ndescription: mock\n---\n", encoding="utf-8"
        )
        plain_dir = guard6b_dir / "plain-dir"
        plain_dir.mkdir()
        (guard6b_dir / "dest").mkdir()
        expect_rejection(
            guard6b_dir, guard6b_source, [plain_dir / "../dest"], guard6b_dir / "backup", [plain_dir]
        )

        # Safety guard 6c: refuse --remove-legacy whose parent symlink + '..' resolves actual_entry to a planned symlink
        guard6c_dir = tmp_path / "guard6c-legacy-parent-symlink-dotdot"
        guard6c_source = guard6c_dir / "mock-source"
        (guard6c_source / "skills/blueprint").mkdir(parents=True)
        (guard6c_source / "skills/blueprint/SKILL.md").write_text(
            "---\nname: blueprint\ndescription: mock\n---\n", encoding="utf-8"
        )
        real_target = guard6c_dir / "real-target"
        (real_target / "sub").mkdir(parents=True)
        elsewhere = guard6c_dir / "elsewhere"
        elsewhere.mkdir()
        os.symlink(elsewhere, real_target / "blueprint")
        parent_alias = guard6c_dir / "parent-alias"
        os.symlink(real_target / "sub", parent_alias)
        expect_rejection(
            guard6c_dir, guard6c_source, [real_target], guard6c_dir / "backup",
            [parent_alias / "../blueprint"],
        )

        # Safety guard 7: refuse --backup-dir inside canonical skills/ or depending on a removed legacy path
        for case_label in (
            "inside-source", "depends-on-legacy", "redirected-backup", "missing-before-parent",
            "dangling-mirror", "file-in-mirror",
        ):
            g7_dir = tmp_path / f"guard7-{case_label}"
            g7_source = g7_dir / "mock-source"
            (g7_source / "skills/blueprint").mkdir(parents=True)
            (g7_source / "skills/blueprint/SKILL.md").write_text(
                "---\nname: blueprint\ndescription: mock\n---\n", encoding="utf-8"
            )
            g7_target = g7_dir / "target"
            (g7_target / "blueprint").mkdir(parents=True)
            (g7_target / "blueprint/SKILL.md").write_text("old", encoding="utf-8")
            legacy_holder = g7_dir / "legacy-holder"
            legacy_holder.mkdir()
            bad_backup: Path | None = g7_dir / "backup"
            legacy_arg: list[Path] = []
            if case_label == "inside-source":
                bad_backup = g7_source / "skills/backup"
            elif case_label == "depends-on-legacy":
                bak_link = g7_dir / "bak-link"
                os.symlink(legacy_holder, bak_link)
                bad_backup = bak_link / "nested-backup"
                legacy_arg = [legacy_holder]
            elif case_label in {"redirected-backup", "dangling-mirror", "file-in-mirror"}:
                mirror = bad_backup / g7_target.relative_to(g7_target.anchor)
                mirror.parent.mkdir(parents=True)
                preserved = g7_dir / "verify-local"
                preserved.mkdir()
                if case_label == "file-in-mirror":
                    mirror.touch()
                elif case_label == "dangling-mirror":
                    (bad_backup / "kept").mkdir()
                    mirror.symlink_to(bad_backup / "absent/../kept", target_is_directory=True)
                else:
                    mirror.symlink_to(preserved, target_is_directory=True)
            else:
                g7_target = g7_dir / "missing/../target"
                bad_backup = None
            expect_rejection(g7_dir, g7_source, [g7_dir / "new-target", g7_target], bad_backup, legacy_arg)

        # An unreachable legacy spelling is a no-op, even if its normalized name exists.
        keep = guard6b_dir / "keep.py"
        keep.write_text("keep", encoding="utf-8")
        install_symlinks.install_to_targets(
            guard6b_source, [guard6b_dir / "dest"], remove_legacy=[guard6b_dir / "missing/../keep.py"]
        )
        if keep.read_text(encoding="utf-8") != "keep":
            errors.append("unreachable legacy spelling removed a different file")

        # A skipped removal does not make the reachable backup root unsafe.
        saved = guard6b_dir / "saved"
        saved.mkdir()
        checker = guard6b_dir / "checker.py"
        checker.write_text("old", encoding="utf-8")
        install_symlinks.install_to_targets(
            guard6b_source, [guard6b_dir / "dest"], saved,
            [guard6b_dir / "missing/../saved", checker],
        )
        if (saved / checker.relative_to(checker.anchor)).read_text(encoding="utf-8") != "old":
            errors.append("unreachable cleanup path interfered with a valid backup")

        # Shared symlink parent positive test: --target and --remove-legacy sharing a symlink parent must succeed
        shared_root_alias = tmp_path / "shared-root-alias"
        os.symlink(tmp_path / "repo-b", shared_root_alias)
        target_b_via_alias = shared_root_alias / ".agents/skills"
        legacy_via_shared_parent = shared_root_alias / "tools/check_math_mode.py"

        # Normal install + chained relative symlink rewrite
        install_symlinks.install_to_targets(
            source_root=root,
            targets=[target_a, target_b_via_alias, target_c],
            backup_root=backup_dir,
            remove_legacy=[legacy_via_shared_parent],
        )
        # Idempotent second run
        install_symlinks.install_to_targets(
            source_root=root,
            targets=[target_a, target_b_via_alias, target_c],
            backup_root=backup_dir,
            remove_legacy=[legacy_via_shared_parent],
        )

        errors.extend(
            verify_installed_targets(
                root,
                [target_a, target_b, target_c],
                expected_preserved=[f"{target_b}:verify-certificate-graph"],
            )
        )
        if legacy_checker.exists():
            errors.append("Legacy checker was not removed in isolated install test")

        backed_legacy_skill = (
            backup_dir / str(Path(os.path.abspath(str(target_b_via_alias / "math-mode")))).lstrip("/") / "SKILL.md"
        )
        if not backed_legacy_skill.is_file():
            errors.append("Replaced legacy math-mode skill backup missing in isolated install test")

        backed_checker = backup_dir / str(Path(os.path.abspath(str(legacy_via_shared_parent)))).lstrip("/")
        if not backed_checker.is_file():
            errors.append("Legacy checker backup missing in isolated install test")
    return errors


def run_negative_calibration(root: Path) -> list[str]:
    """Prove the validator catches each injected fault with its expected diagnostic."""
    errors: list[str] = []

    def expect_failure(case_name: str, expected_substr: str, mutate_fn, use_fleet: bool = False) -> None:
        with tempfile.TemporaryDirectory(prefix=f"no-more-math-neg-{case_name}-") as tmp:
            tmp_path = Path(tmp)
            clone = tmp_path / "repo"
            shutil.copytree(
                root,
                clone,
                ignore=shutil.ignore_patterns(".git", "__pycache__", ".pytest_cache", ".venv"),
            )
            fleet_file: Path | None = None
            if use_fleet:
                fleet_file = tmp_path / "presets.json"
                fleet_file.write_text(
                    json.dumps({"skills": {"blueprint": {}}}), encoding="utf-8"
                )
            mutate_fn(clone)
            found = validate_repo(clone, fleet_presets=fleet_file)
            if not any(expected_substr in err for err in found):
                errors.append(
                    f"Negative calibration FAILED ({case_name}): expected error containing "
                    f"{expected_substr!r}, got {found!r}"
                )

    def replace_once(repo: Path, path: str, old: str, new: str) -> None:
        file = repo / path
        file.write_text(file.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")

    entry = "skills/math-mode/SKILL.md"
    expect_failure(
        "duplicate-key", "duplicate key 'name'",
        lambda r: replace_once(r, entry, "name: math-mode", "name: wrong\nname: math-mode"),
    )
    expect_failure(
        "missing-companion", "Add `math-help`",
        lambda r: replace_once(r, entry, "`math-help`", "`other-help`"),
    )
    expect_failure(
        "plain-text-route", "missing route link to playbooks/prove.md",
        lambda r: replace_once(r, entry, "[prove](playbooks/prove.md)", "playbooks/prove.md"),
    )
    expect_failure(
        "missing-root-index", "Missing required root doc: AGENTS.md",
        lambda r: (r / "AGENTS.md").unlink(),
    )
    expect_failure(
        "missing-agent-guide", "Broken link in AGENTS.md",
        lambda r: (r / "docs/agents/domain.md").unlink(),
    )
    expect_failure(
        "broken-domain-link", "Broken link in docs/agents/domain.md",
        lambda r: replace_once(r, "docs/agents/domain.md", "../../GLOSSARY.md", "../../gone.md"),
    )
    expect_failure(
        "drifted-bundled-prompt",
        "Stale bundled copy",
        lambda r: (r / "skills/math-mode/references/math-agent.md").write_text(
            "drifted\n", encoding="utf-8"
        ),
    )
    expect_failure(
        "broken-link",
        "Broken link",
        lambda r: (r / "skills/math-mode/SKILL.md").write_text(
            (r / "skills/math-mode/SKILL.md").read_text(encoding="utf-8")
            + "\n[broken][ref]\n\n[ref]: playbooks/does-not-exist.md\n",
            encoding="utf-8",
        ),
    )
    expect_failure(
        "package-boundary-escape",
        "Link escapes package boundary",
        lambda r: (r / "skills/math-mode/SKILL.md").write_text(
            (r / "skills/math-mode/SKILL.md").read_text(encoding="utf-8")
            + "\n[escape]: ../../README.md\n",
            encoding="utf-8",
        ),
    )
    expect_failure(
        "principle-missing-disable-model-invocation",
        "must set disable-model-invocation: true",
        lambda r: (r / "skills/principle-statement-fidelity/SKILL.md").write_text(
            "---\nname: principle-statement-fidelity\ndescription: test\n---\n# Test\n",
            encoding="utf-8",
        ),
    )
    expect_failure(
        "codex-implicit-workflow",
        "blueprint must ship the explicit-only Codex policy",
        lambda r: (r / "skills/blueprint/agents/openai.yaml").write_text(
            "policy:\n  allow_implicit_invocation: true\n", encoding="utf-8"
        ),
    )
    expect_failure(
        "setup-no-longer-implicit",
        "setup-math-mode must retain default implicit invocation",
        lambda r: shutil.copytree(r / "skills/blueprint/agents", r / "skills/setup-math-mode/agents"),
    )
    expect_failure(
        "math-mode-no-longer-implicit",
        "math-mode must retain default implicit invocation",
        lambda r: shutil.copytree(r / "skills/blueprint/agents", r / "skills/math-mode/agents"),
    )
    expect_failure(
        "forbidden-model-in-routing",
        "Forbidden model family",
        lambda r: (r / "skills/setup-math-mode/SKILL.md").write_text(
            (r / "skills/setup-math-mode/SKILL.md").read_text(encoding="utf-8")
            + "\nrefute reviewers: deepseek-r1  # 禁用测试\n",
            encoding="utf-8",
        ),
    )
    expect_failure(
        "missing-required-skill",
        "Missing skill directories",
        lambda r: shutil.rmtree(r / "skills/refute"),
    )
    expect_failure(
        "fleet-name-collision",
        "Skill name collision with fleet presets",
        lambda _r: None,
        use_fleet=True,
    )
    expect_failure(
        "invalid-frontmatter-scalar",
        "Invalid YAML frontmatter",
        lambda r: (r / "skills/refute/SKILL.md").write_text(
            "---\nname: refute\ndescription: Math: Proof\n---\n# Refute\n",
            encoding="utf-8",
        ),
    )
    expect_failure(
        "invalid-frontmatter-quoted-garbage",
        "Invalid YAML frontmatter",
        lambda r: (r / "skills/refute/SKILL.md").write_text(
            '---\nname: refute\ndescription: "A" "B"\n---\n# Refute\n',
            encoding="utf-8",
        ),
    )
    expect_failure(
        "invalid-frontmatter-string-boolean",
        "Invalid YAML frontmatter",
        lambda r: (r / "skills/principle-statement-fidelity/SKILL.md").write_text(
            '---\nname: principle-statement-fidelity\ndescription: test\ndisable-model-invocation: "true"\n---\n# Test\n',
            encoding="utf-8",
        ),
    )
    expect_failure(
        "missing-exact-pstack-hook",
        "missing Not-shipped-here pstack skill hook: ketchup",
        lambda r: (r / "skills/math-mode/SKILL.md").write_text(
            (r / "skills/math-mode/SKILL.md")
            .read_text(encoding="utf-8")
            .replace("`ketchup`", "`summary-brief`"),
            encoding="utf-8",
        ),
    )
    expect_failure(
        "prose-only-pstack-hook",
        "missing Not-shipped-here pstack skill hook: why",
        lambda r: (r / "skills/math-mode/SKILL.md").write_text(
            (r / "skills/math-mode/SKILL.md")
            .read_text(encoding="utf-8")
            .replace("`why`", "`trace-origin`")
            + "\nExplain why the theorem holds.\n",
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

    ran_self_tests = False
    if not errors and not args.skip_self_tests:
        ran_self_tests = True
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

    self_test_msg = (
        "isolated install & negative calibrations passed"
        if ran_self_tests
        else "self-tests skipped"
    )
    print(
        f"PASS: {len(ALL_SKILLS)} skills, {len(PLAYBOOKS)} playbooks, "
        f"{len(CANONICAL_AGENTS)} agents, {len(NOT_SHIPPED_PSTACK_SKILLS)} pstack hooks, "
        f"{self_test_msg}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
