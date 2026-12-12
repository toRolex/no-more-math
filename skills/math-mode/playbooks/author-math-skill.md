### Author Math Skill

1. Check local coverage and global `pstack` first. Prefer refining a playbook or adding a negative calibration over another skill. Check fleet presets when available.
2. Read companions via `../<skill-name>/SKILL.md` from the selected skill. Follow `~/.agents/model-availability.md`.
3. Edit prompts in `agents/`, then run `uv run --locked python scripts/sync_resources.py`.
4. When routes or headings change, update the entry point, README, glossary and validator together. Run `uv run --locked python scripts/sync_resources.py --check` and `uv run --locked python scripts/validate_suite.py`.
5. Clean prose with `unslop`. For a new skill, update symlinks via `scripts/install_symlinks.py` only if authorized, then verify with `--check-install`.

Report the problem solved, files changed, exact check outputs and whether symlinks changed.
