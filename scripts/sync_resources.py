"""Synchronize portable bundled agent prompt copies from canonical sources.

Usage:
  uv run python scripts/sync_resources.py
  uv run python scripts/sync_resources.py --check
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

# Mapping of (source_relative_path, target_relative_path, agent_label)
BUNDLED_PROMPTS: tuple[tuple[str, str, str], ...] = (
    (
        "agents/math-agent.md",
        "skills/math-mode/references/math-agent.md",
        "math-agent",
    ),
    (
        "agents/statement-auditor.md",
        "skills/math-mode/references/statement-auditor.md",
        "statement-auditor",
    ),
    (
        "agents/statement-auditor.md",
        "skills/create-lean-verifier/references/statement-auditor.md",
        "statement-auditor",
    ),
    (
        "agents/statement-auditor.md",
        "skills/maintain-lean-verifier/references/statement-auditor.md",
        "statement-auditor",
    ),
)

FRONTMATTER_RE = re.compile(r"\A---\s*\n.*?\n---\s*\n+", re.S)


def render_portable_prompt(source_text: str, source_rel: str, label: str) -> str:
    """Strip agent-registration frontmatter and prepend a portable resource header."""
    body = FRONTMATTER_RE.sub("", source_text, count=1).lstrip("\n")
    header = (
        f"> Prompt resource for a generic subagent (`{label}`). "
        f"Generated from `{source_rel}`; run `uv run python scripts/sync_resources.py` after editing the source.\n\n"
    )
    return header + body.rstrip("\n") + "\n"


def sync_all(root: Path, check_only: bool = False) -> list[str]:
    """Sync or verify all bundled prompt resources. Returns a list of error messages."""
    errors: list[str] = []
    for src_rel, dst_rel, label in BUNDLED_PROMPTS:
        src = root / src_rel
        dst = root / dst_rel
        if not src.is_file():
            errors.append(f"Missing canonical source: {src_rel}")
            continue
        expected = render_portable_prompt(src.read_text(encoding="utf-8"), src_rel, label)
        if check_only:
            if not dst.is_file():
                errors.append(f"Missing bundled copy: {dst_rel}")
            elif dst.read_text(encoding="utf-8") != expected:
                errors.append(f"Stale bundled copy: {dst_rel} (out of sync with {src_rel})")
        else:
            dst.parent.mkdir(parents=True, exist_ok=True)
            dst.write_text(expected, encoding="utf-8")
    return errors


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, default=ROOT, help="Repository root path")
    parser.add_argument("--check", action="store_true", help="Verify freshness without writing")
    args = parser.parse_args(argv)

    errors = sync_all(args.root.resolve(), check_only=args.check)
    if errors:
        for err in errors:
            print(f"ERROR: {err}", file=sys.stderr)
        return 1
    mode = "CHECK PASS" if args.check else "SYNC OK"
    print(f"{mode}: {len(BUNDLED_PROMPTS)} portable prompt resources verified.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
