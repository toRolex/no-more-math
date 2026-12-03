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
from collections import deque
from dataclasses import dataclass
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


def _backup_destination(path: Path, root: Path, reserved: set[Path]) -> Path:
    relative = Path(os.path.abspath(path)).relative_to("/")
    parent = _trace_path(root / relative.parent, for_creation=True).resolved
    if not parent.is_relative_to(root):
        raise ValueError(f"Refusing backup destination outside {root}: {parent}")
    dest = parent / relative.name
    index = 0
    while dest in reserved or dest.exists() or dest.is_symlink():
        index += 1
        dest = parent / f"{relative.name}.bak.{index}"
    if any(_paths_overlap(dest, other) for other in reserved):
        raise ValueError(f"Refusing overlapping backup destinations: {dest}")
    return dest


def _copy_backup(path: Path, dest: Path) -> None:
    """Copy to the destination reserved and checked during preflight."""
    if dest.exists() or dest.is_symlink():
        raise ValueError(f"Refusing to overwrite a backup: {dest}")
    dest.parent.mkdir(parents=True, exist_ok=True)
    if path.is_symlink():
        os.symlink(os.readlink(path), dest)
    elif path.is_dir():
        shutil.copytree(path, dest, symlinks=True)
    else:
        shutil.copy2(path, dest)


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
    backup_dest: Path | None,
    dry_run: bool,
    report: dict[str, list[str]],
) -> None:
    """Back up an existing conflicting path (required) and replace it with a direct absolute symlink."""
    exists_or_link = link_path.is_symlink() or link_path.exists()
    if exists_or_link and backup_dest is None:
        raise ValueError(
            f"Refusing to replace existing entry without --backup-dir: {link_path}"
        )
    if not dry_run:
        if exists_or_link:
            assert backup_dest is not None
            _copy_backup(link_path, backup_dest)
            report["backed_up"].append(f"{link_path} -> {backup_dest}")
            remove_entry(link_path)
        os.symlink(expected_target, link_path)
        if not _is_direct_absolute_link(link_path, expected_target):
            raise RuntimeError(
                f"Symlink verification failed for {link_path}: "
                f"raw={os.readlink(link_path)}, real={os.path.realpath(link_path)}, "
                f"expected={expected_target}"
            )
    report["linked"].append(f"{link_path} -> {expected_target}")


@dataclass(frozen=True)
class PathTrace:
    """POSIX component-order trace of a filesystem path."""

    resolved: Path
    actual_entry: Path
    traversed_entries: frozenset[Path]
    traversed_symlinks: frozenset[Path]


def _trace_path(path: Path, max_links: int = 40, *, for_creation: bool = False) -> PathTrace:
    """Trace path in POSIX component order without collapsing '..' before symlink expansion.

    Records every non-root directory and symlink component traversed, as well as the exact
    entry operated on without following a final symlink (`actual_entry`).
    """
    raw_str = str(path)
    full_str = raw_str if os.path.isabs(raw_str) else os.path.join(os.getcwd(), raw_str)
    filtered = [p for p in full_str.split("/") if p and p != "."]

    traversed_entries: set[Path] = set()
    traversed_symlinks: set[Path] = set()
    remaining_links = max_links

    def _consume(start: Path, parts: list[str]) -> Path:
        nonlocal remaining_links
        cur = start
        queue: deque[str] = deque(parts)
        while queue:
            part = queue.popleft()
            if part in ("", "."):
                continue
            if part == "..":
                if for_creation and not cur.is_dir():
                    raise ValueError(f"Cannot traverse {cur}/.. before creating {path}")
                cur = cur.parent
                continue
            candidate = cur / part
            traversed_entries.add(candidate)
            if for_creation and (candidate.exists() or candidate.is_symlink()) and not candidate.is_dir():
                raise ValueError(f"Cannot create a directory through {candidate}: {path}")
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
        return cur

    if not filtered:
        root_p = Path("/")
        return PathTrace(root_p, root_p, frozenset(), frozenset())

    if filtered[-1] == "..":
        resolved = _consume(Path("/"), filtered)
        return PathTrace(
            resolved=resolved,
            actual_entry=resolved,
            traversed_entries=frozenset(traversed_entries),
            traversed_symlinks=frozenset(traversed_symlinks),
        )

    parent_resolved = _consume(Path("/"), filtered[:-1])
    actual_entry = parent_resolved / filtered[-1]
    resolved = _consume(parent_resolved, [filtered[-1]])
    return PathTrace(
        resolved=resolved,
        actual_entry=actual_entry,
        traversed_entries=frozenset(traversed_entries),
        traversed_symlinks=frozenset(traversed_symlinks),
    )


def _paths_overlap(a: Path, b: Path) -> bool:
    """Return True if path a and path b are equal or one is an ancestor of the other."""
    return a == b or a in b.parents or b in a.parents


def _is_under_or_equal(path: Path, ancestor: Path) -> bool:
    """Return True if path equals ancestor or sits inside ancestor."""
    return path == ancestor or ancestor in path.parents


def install_to_targets(
    source_root: Path,
    targets: list[Path],
    backup_root: Path | None = None,
    remove_legacy: list[Path] | None = None,
    dry_run: bool = False,
) -> dict[str, list[str]]:
    """Install direct absolute symlinks for all skills to each target directory.

    Guards against installing into the canonical source skills/ directory,
    guards against --target, --remove-legacy, or --backup-dir overlapping planned
    symlink targets, canonical sources, or required path dependencies (in full POSIX
    component order), preserves unrelated skill directories (such as project-local
    verify-* skills), and requires --backup-dir before replacing or removing any entry.
    """
    source_root = source_root.resolve()
    source_skills_dir = (source_root / "skills").resolve()
    skills = discover_skills(source_root)
    if not skills:
        raise RuntimeError(f"No skills found under {source_skills_dir}")

    planned_targets: set[Path] = set()
    target_traces: list[tuple[Path, PathTrace]] = []
    for target_dir in targets:
        trace = _trace_path(target_dir, for_creation=True)
        for view in {trace.resolved, trace.actual_entry} | trace.traversed_symlinks:
            if _is_under_or_equal(view, source_skills_dir):
                raise ValueError(
                    f"Refusing to install symlinks inside canonical source skills directory: {target_dir}"
                )
        target_traces.append((target_dir, trace))
        for base in {trace.resolved, trace.actual_entry, Path(os.path.abspath(str(target_dir)))}:
            for skill_src in skills:
                planned_targets.add(base / skill_src.name)

    for target_dir, trace in target_traces:
        for view in trace.traversed_entries:
            for planned in planned_targets:
                if _is_under_or_equal(view, planned):
                    raise ValueError(
                        f"Refusing overlapping --target path '{target_dir}' traversing planned symlink '{planned}'"
                    )

    all_target_dependencies: set[Path] = {
        entry for _, trace in target_traces for entry in trace.traversed_entries
    }

    existing_legacy: list[Path] = []
    legacy_removal_roots: set[Path] = set()
    for legacy in remove_legacy or []:
        ltrace = _trace_path(legacy)
        for view in {ltrace.actual_entry, ltrace.resolved}:
            if _paths_overlap(view, source_skills_dir):
                raise ValueError(
                    f"Refusing --remove-legacy path '{legacy}' overlapping canonical source '{source_skills_dir}'"
                )
            for planned in planned_targets:
                if _paths_overlap(view, planned):
                    raise ValueError(
                        f"Refusing overlapping --remove-legacy path '{legacy}' with planned symlink '{planned}'"
                    )
        for link in ltrace.traversed_symlinks:
            if _is_under_or_equal(link, source_skills_dir):
                raise ValueError(
                    f"Refusing --remove-legacy path '{legacy}' traversing canonical source '{source_skills_dir}'"
                )
        for entry in ltrace.traversed_entries:
            for planned in planned_targets:
                if _is_under_or_equal(entry, planned):
                    raise ValueError(
                        f"Refusing --remove-legacy path '{legacy}' traversing planned symlink '{planned}'"
                    )
        removal_root = ltrace.actual_entry
        if legacy.is_symlink() or legacy.exists():
            existing_legacy.append(legacy)
            legacy_removal_roots.add(removal_root)
        for dep in all_target_dependencies:
            if _is_under_or_equal(dep, removal_root):
                raise ValueError(
                    f"Refusing --remove-legacy path '{legacy}' removing path '{dep}' required by --target"
                )

    paths_requiring_backup: list[Path] = []
    for target_dir in targets:
        for skill_src in skills:
            link_path = target_dir / skill_src.name
            expected_target = skill_src.resolve()
            if _is_direct_absolute_link(link_path, expected_target):
                continue
            if link_path.is_symlink() or link_path.exists():
                paths_requiring_backup.append(link_path)
    paths_requiring_backup.extend(existing_legacy)

    if paths_requiring_backup and backup_root is None:
        raise ValueError(
            f"Refusing to replace or remove existing entry without --backup-dir: {paths_requiring_backup[0]}"
        )

    backup_destinations: dict[Path, Path] = {}
    if backup_root is not None:
        protected = {source_skills_dir, *planned_targets}
        unsafe = protected | legacy_removal_roots

        def check_backup_trace(trace: PathTrace) -> None:
            for entry in trace.traversed_entries:
                if any(_is_under_or_equal(entry, path) for path in unsafe):
                    raise ValueError(f"Refusing backup path through protected entry {entry}")

        root_trace = _trace_path(backup_root, for_creation=True)
        check_backup_trace(root_trace)
        reserved: set[Path] = set()
        for src in dict.fromkeys(paths_requiring_backup):
            dest = _backup_destination(src, root_trace.resolved, reserved)
            if any(_paths_overlap(dest, path) for path in unsafe):
                raise ValueError(f"Refusing backup destination overlapping protected entry: {dest}")
            check_backup_trace(_trace_path(dest))
            reserved.add(dest)
            backup_destinations[src] = dest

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
            _replace_with_symlink(link_path, expected_target, backup_destinations.get(link_path), dry_run, report)

    for legacy in existing_legacy:
        if not legacy.exists() and not legacy.is_symlink():
            continue
        if not dry_run:
            dest = backup_destinations[legacy]
            _copy_backup(legacy, dest)
            report["backed_up"].append(f"{legacy} -> {dest}")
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
