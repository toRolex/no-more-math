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


def _trace_path(path: Path, max_links: int = 40) -> tuple[set[Path], set[Path]]:
    """Trace path in POSIX component order without collapsing '..' before symlink expansion.

    Returns (terminal_views, traversed_symlinks) so preflight can check terminal overlap
    independently from intermediate symlinks that planned writes would replace.
    """
    from collections import deque

    raw_str = str(path)
    full_str = raw_str if os.path.isabs(raw_str) else os.path.join(os.getcwd(), raw_str)
    queue: deque[str] = deque(p for p in full_str.split("/") if p)
    cur = Path("/")
    traversed_symlinks: set[Path] = set()
    remaining_links = max_links

    while queue:
        part = queue.popleft()
        if part in ("", "."):
            continue
        if part == "..":
            cur = cur.parent
            continue
        candidate = cur / part
        if candidate.is_symlink():
            traversed_symlinks.add(candidate)
            if remaining_links <= 0:
                raise ValueError(f"Symlink resolution depth exceeded for path: {path}")
            remaining_links -= 1
            raw_target = os.readlink(candidate)
            target_parts = [p for p in raw_target.split("/") if p]
            if os.path.isabs(raw_target):
                cur = Path("/")
            for tp in reversed(target_parts):
                queue.appendleft(tp)
        else:
            cur = candidate

    terminal_views: set[Path] = {cur, Path(os.path.abspath(str(path)))}
    if not traversed_symlinks:
        terminal_views.add(_canonical_entry(path))
    return terminal_views, traversed_symlinks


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
    target_traces: list[tuple[Path, set[Path], set[Path]]] = []
    for target_dir in targets:
        terminal_views, traversed_symlinks = _trace_path(target_dir)
        for view in terminal_views | traversed_symlinks:
            if view == source_skills_dir or source_skills_dir in view.parents:
                raise ValueError(
                    f"Refusing to install symlinks inside canonical source skills directory: {target_dir}"
                )
        target_traces.append((target_dir, terminal_views, traversed_symlinks))
        for view in terminal_views:
            for skill_src in skills:
                planned_targets.add(view / skill_src.name)

    for target_dir, terminal_views, traversed_symlinks in target_traces:
        for view in terminal_views | traversed_symlinks:
            for planned in planned_targets:
                if view == planned or planned in view.parents:
                    raise ValueError(
                        f"Refusing overlapping --target path '{target_dir}' traversing planned symlink '{planned}'"
                    )

    all_target_traversed_symlinks = {
        link for _, _, syms in target_traces for link in syms
    }

    for legacy in remove_legacy or []:
        legacy_terminals, legacy_symlinks = _trace_path(legacy)
        for view in legacy_terminals:
            if _paths_overlap(view, source_skills_dir):
                raise ValueError(
                    f"Refusing --remove-legacy path '{legacy}' overlapping canonical source '{source_skills_dir}'"
                )
            for planned in planned_targets:
                if _paths_overlap(view, planned):
                    raise ValueError(
                        f"Refusing overlapping --remove-legacy path '{legacy}' with planned symlink '{planned}'"
                    )
        for link in legacy_symlinks:
            if link == source_skills_dir or source_skills_dir in link.parents:
                raise ValueError(
                    f"Refusing --remove-legacy path '{legacy}' traversing canonical source '{source_skills_dir}'"
                )
            for planned in planned_targets:
                if link == planned or planned in link.parents:
                    raise ValueError(
                        f"Refusing --remove-legacy path '{legacy}' traversing planned symlink '{planned}'"
                    )
        removal_roots = {_canonical_entry(legacy), Path(os.path.abspath(str(legacy)))}
        if not legacy.is_symlink():
            removal_roots.update(legacy_terminals)
        for tlink in all_target_traversed_symlinks:
            for root_p in removal_roots:
                if tlink == root_p or root_p in tlink.parents:
                    raise ValueError(
                        f"Refusing --remove-legacy path '{legacy}' removing symlink '{tlink}' required by --target"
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
