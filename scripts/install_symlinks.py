"""Idempotently back up legacy math-mode files and install direct absolute skill symlinks.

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


def _unique_backup_dest(base_dest: Path) -> Path:
    """Return a non-colliding destination path inside backup_root."""
    if not base_dest.exists() and not base_dest.is_symlink():
        return base_dest
    idx = 1
    while True:
        candidate = base_dest.parent / f"{base_dest.name}.bak.{idx}"
        if not candidate.exists() and not candidate.is_symlink():
            return candidate
        idx += 1


def backup_path(path: Path, backup_root: Path) -> Path:
    """Copy a file, directory, or symlink into backup_root without overwriting prior backups."""
    abs_path = Path(os.path.abspath(str(path)))
    rel = Path(str(abs_path).lstrip("/"))
    dest = _unique_backup_dest(backup_root / rel)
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


def _is_direct_absolute_link(link_path: Path, expected_target: Path) -> bool:
    """Return True only when link_path is a direct absolute symlink to expected_target."""
    if not link_path.is_symlink():
        return False
    raw_target = Path(os.readlink(link_path))
    return raw_target.is_absolute() and raw_target == expected_target and Path(
        os.path.realpath(link_path)
    ) == expected_target


def _replace_with_symlink(
    link_path: Path,
    expected_target: Path,
    backup_root: Path | None,
    dry_run: bool,
    report: dict[str, list[str]],
) -> None:
    """Back up an existing conflicting path (required) and replace it with a direct absolute symlink."""
    exists_or_link = link_path.is_symlink() or link_path.exists()
    if exists_or_link and backup_root is None:
        raise ValueError(
            f"Refusing to replace existing entry without --backup-dir: {link_path}"
        )
    if not dry_run:
        if exists_or_link:
            assert backup_root is not None
            backed = backup_path(link_path, backup_root)
            report["backed_up"].append(f"{link_path} -> {backed}")
            remove_entry(link_path)
        os.symlink(expected_target, link_path)
        if not _is_direct_absolute_link(link_path, expected_target):
            raise RuntimeError(
                f"Symlink verification failed for {link_path}: "
                f"raw={os.readlink(link_path)}, real={os.path.realpath(link_path)}, "
                f"expected={expected_target}"
            )
    report["linked"].append(f"{link_path} -> {expected_target}")


def _canonical_entry(path: Path) -> Path:
    """Resolve symlinks in parent directories while preserving the final path entry identity."""
    abs_p = Path(os.path.abspath(str(path)))
    return abs_p.parent.resolve() / abs_p.name


def _walk_symlink_chain(path: Path, max_links: int = 40) -> set[Path]:
    """Return every symlink traversed while resolving path, plus its terminal representations."""
    visited: set[Path] = set()
    abs_path = Path(os.path.abspath(str(path)))
    visited.add(abs_path)
    visited.add(_canonical_entry(abs_path))
    visited.add(abs_path.resolve())

    def _expand(current: Path, remaining_links: int) -> None:
        cur = Path(current.anchor or "/")
        for idx, part in enumerate(current.parts):
            if idx == 0 and part == current.anchor:
                continue
            cur = Path(os.path.normpath(str(cur / part)))
            if cur.is_symlink():
                visited.add(cur)
                if remaining_links <= 0:
                    raise ValueError(f"Symlink resolution depth exceeded for path: {path}")
                raw = Path(os.readlink(cur))
                target = raw if raw.is_absolute() else (cur.parent / raw)
                rest = current.parts[idx + 1 :]
                next_path = Path(os.path.normpath(str(target.joinpath(*rest)))) if rest else Path(
                    os.path.normpath(str(target))
                )
                visited.add(Path(os.path.normpath(str(target))))
                _expand(next_path, remaining_links - 1)
                return
        visited.add(cur)

    _expand(abs_path, max_links)
    return visited


def _paths_overlap(a: Path, b: Path) -> bool:
    """Return True if path a and path b are equal or one is an ancestor of the other."""
    return a == b or a in b.parents or b in a.parents


def install_to_targets(
    source_root: Path,
    targets: list[Path],
    backup_root: Path | None = None,
    remove_legacy: list[Path] | None = None,
    dry_run: bool = False,
) -> dict[str, list[str]]:
    """Install direct absolute symlinks for all skills to each target directory.

    Guards against installing into the canonical source skills/ directory,
    guards against --remove-legacy overlapping planned symlink targets or canonical
    sources (including through parent directory symlink aliases), preserves unrelated
    skill directories (such as project-local verify-* skills), and requires
    --backup-dir before replacing or removing any existing entry.
    """
    source_root = source_root.resolve()
    source_skills_dir = (source_root / "skills").resolve()
    skills = discover_skills(source_root)
    if not skills:
        raise RuntimeError(f"No skills found under {source_skills_dir}")

    planned_targets: set[Path] = set()
    target_views_list: list[tuple[Path, set[Path]]] = []
    for target_dir in targets:
        views = _walk_symlink_chain(target_dir)
        for view in views:
            if view == source_skills_dir or source_skills_dir in view.parents:
                raise ValueError(
                    f"Refusing to install symlinks inside canonical source skills directory: {target_dir}"
                )
        target_views_list.append((target_dir, views))
        abs_target = Path(os.path.abspath(str(target_dir)))
        canon_target = _canonical_entry(target_dir)
        resolved_target = target_dir.resolve()
        for skill_src in skills:
            planned_targets.add(abs_target / skill_src.name)
            planned_targets.add(canon_target / skill_src.name)
            planned_targets.add(resolved_target / skill_src.name)

    for target_dir, views in target_views_list:
        for view in views:
            for planned in planned_targets:
                if view == planned or planned in view.parents:
                    raise ValueError(
                        f"Refusing overlapping --target path '{target_dir}' traversing planned symlink '{planned}'"
                    )

    for legacy in remove_legacy or []:
        legacy_views = _walk_symlink_chain(legacy)
        for view in legacy_views:
            if _paths_overlap(view, source_skills_dir):
                raise ValueError(
                    f"Refusing --remove-legacy path '{legacy}' overlapping canonical source '{source_skills_dir}'"
                )
            for planned in planned_targets:
                if _paths_overlap(view, planned):
                    raise ValueError(
                        f"Refusing overlapping --remove-legacy path '{legacy}' with planned symlink '{planned}'"
                    )

    if backup_root is None:
        for target_dir in targets:
            for skill_src in skills:
                link_path = target_dir / skill_src.name
                expected_target = skill_src.resolve()
                if _is_direct_absolute_link(link_path, expected_target):
                    continue
                if link_path.is_symlink() or link_path.exists():
                    raise ValueError(
                        f"Refusing to replace existing entry without --backup-dir: {link_path}"
                    )
        for legacy in remove_legacy or []:
            if legacy.exists() or legacy.is_symlink():
                raise ValueError(
                    f"Refusing to remove legacy entry without --backup-dir: {legacy}"
                )

    report: dict[str, list[str]] = {"linked": [], "backed_up": [], "removed_legacy": []}

    for target_dir in targets:
        if not dry_run:
            target_dir.mkdir(parents=True, exist_ok=True)
        for skill_src in skills:
            link_path = target_dir / skill_src.name
            expected_target = skill_src.resolve()

            if _is_direct_absolute_link(link_path, expected_target):
                report["linked"].append(f"{link_path} -> {expected_target}")
                continue
            _replace_with_symlink(link_path, expected_target, backup_root, dry_run, report)

    for legacy in remove_legacy or []:
        if not legacy.exists() and not legacy.is_symlink():
            continue
        if backup_root is None:
            raise ValueError(
                f"Refusing to remove legacy entry without --backup-dir: {legacy}"
            )
        if not dry_run:
            backed = backup_path(legacy, backup_root)
            report["backed_up"].append(f"{legacy} -> {backed}")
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
    parser.add_argument(
        "--backup-dir",
        type=Path,
        help="Backup directory required whenever replacing or removing existing files",
    )
    parser.add_argument(
        "--remove-legacy",
        type=Path,
        action="append",
        default=[],
        help="Legacy file or directory to back up and remove (repeatable)",
    )
    parser.add_argument("--dry-run", action="store_true", help="Plan actions without writing")
    args = parser.parse_args(argv)

    try:
        report = install_to_targets(
            source_root=args.source,
            targets=args.target,
            backup_root=args.backup_dir,
            remove_legacy=args.remove_legacy,
            dry_run=args.dry_run,
        )
    except (OSError, ValueError, RuntimeError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    print(
        f"INSTALL {'DRY-RUN' if args.dry_run else 'OK'}: "
        f"{len(report['linked'])} symlinks, "
        f"{len(report['backed_up'])} backed up, "
        f"{len(report['removed_legacy'])} legacy entries removed."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
