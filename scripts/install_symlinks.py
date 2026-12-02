"""Idempotently back up legacy math-mode files and install absolute skill symlinks.

Usage:
  uv run python scripts/install_symlinks.py \
    --target /path/to/.agents/skills \
    --backup-dir /data1/luolie/tmp/math-mode-unify-backup-2026-12-03
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def discover_skills(source_root: Path) -> list[Path]:
    """Return sorted canonical skill directories containing SKILL.md."""
    skills_dir = source_root / "skills"
    if not skills_dir.is_dir():
        raise FileNotFoundError(f"Missing skills directory: {skills_dir}")
    return sorted(
        p for p in skills_dir.iterdir() if p.is_dir() and (p / "SKILL.md").is_file()
    )


def backup_path(path: Path, backup_root: Path) -> Path:
    """Copy a file or directory into backup_root preserving its absolute path layout."""
    rel = Path(str(path.resolve()).lstrip("/")) if not path.is_symlink() else Path(str(path).lstrip("/"))
    dest = backup_root / rel
    if dest.exists() or dest.is_symlink():
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink():
        os.symlink(os.readlink(path), dest)
    elif path.is_dir():
        shutil.copytree(path, dest, symlinks=True)
    else:
        shutil.copy2(path, dest)
    return dest


def remove_entry(path: Path) -> None:
    """Remove a file, symlink, or directory."""
    if path.is_symlink() or path.is_file():
        path.unlink()
    elif path.is_dir():
        shutil.rmtree(path)


def install_to_targets(
    source_root: Path,
    targets: list[Path],
    backup_root: Path | None = None,
    remove_legacy: list[Path] | None = None,
    dry_run: bool = False,
) -> dict[str, list[str]]:
    """Install absolute symlinks for all skills to each target directory.

    Preserves unrelated skill directories (such as project-local verify-* skills).
    Backs up any replaced non-symlink entries or legacy files before removing them.
    """
    source_root = source_root.resolve()
    skills = discover_skills(source_root)
    if not skills:
        raise RuntimeError(f"No skills found under {source_root / 'skills'}")

    report: dict[str, list[str]] = {"linked": [], "backed_up": [], "removed_legacy": []}

    for target_dir in targets:
        if not dry_run:
            target_dir.mkdir(parents=True, exist_ok=True)
        for skill_src in skills:
            link_path = target_dir / skill_src.name
            expected_target = skill_src.resolve()

            if link_path.is_symlink():
                if Path(os.path.realpath(link_path)) == expected_target:
                    report["linked"].append(f"{link_path} -> {expected_target}")
                    continue
                if not dry_run:
                    if backup_root is not None:
                        backup_path(link_path, backup_root)
                        report["backed_up"].append(str(link_path))
                    link_path.unlink()
                    os.symlink(expected_target, link_path)
            elif link_path.exists():
                if not dry_run:
                    if backup_root is not None:
                        backup_path(link_path, backup_root)
                        report["backed_up"].append(str(link_path))
                    remove_entry(link_path)
                    os.symlink(expected_target, link_path)
            else:
                if not dry_run:
                    os.symlink(expected_target, link_path)

            if not dry_run:
                resolved = Path(os.path.realpath(link_path))
                if resolved != expected_target:
                    raise RuntimeError(
                        f"Symlink verification failed for {link_path}: got {resolved}, expected {expected_target}"
                    )
            report["linked"].append(f"{link_path} -> {expected_target}")

    for legacy in remove_legacy or []:
        if not legacy.exists() and not legacy.is_symlink():
            continue
        if not dry_run:
            if backup_root is not None:
                backup_path(legacy, backup_root)
                report["backed_up"].append(str(legacy))
            remove_entry(legacy)
        report["removed_legacy"].append(str(legacy))

    return report


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=ROOT, help="Canonical no-more-math repo root")
    parser.add_argument(
        "--target",
        type=Path,
        action="append",
        required=True,
        help="Target skills directory (repeatable)",
    )
    parser.add_argument("--backup-dir", type=Path, help="Backup directory for replaced files")
    parser.add_argument(
        "--remove-legacy",
        type=Path,
        action="append",
        default=[],
        help="Legacy file or directory to back up and remove (repeatable)",
    )
    parser.add_argument("--dry-run", action="store_true", help="Plan actions without writing")
    args = parser.parse_args(argv)

    report = install_to_targets(
        source_root=args.source,
        targets=args.target,
        backup_root=args.backup_dir,
        remove_legacy=args.remove_legacy,
        dry_run=args.dry_run,
    )
    print(
        f"INSTALL {'DRY-RUN' if args.dry_run else 'OK'}: "
        f"{len(report['linked'])} symlinks, "
        f"{len(report['backed_up'])} backed up, "
        f"{len(report['removed_legacy'])} legacy entries removed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
