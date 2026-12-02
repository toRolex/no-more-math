### Author Math Skill

**Add or refine skills, playbooks, principles, or agent prompts in `no-more-math` with zero drift and green black-box validation.**

1. Check necessity first: confirm the gap is not already covered by local skills or the 22 global `pstack` skills (`Not shipped here`). Prefer tightening an existing playbook or adding a validator negative test over creating a redundant skill; verify zero name collisions with `fleet` presets (`principle-subtract-before-you-add`, `principle-encode-lessons-in-structure`).
2. Follow package and authoring contracts: valid flat YAML frontmatter (`name` matches directory; `disable-model-invocation: true` with one-line human descriptions on user-only and principle skills, model-facing trigger descriptions on skills invoked by other skills); relative Markdown links stay inside each skill package (reference sibling skills by backticked name); honor `~/.agents/model-availability.md` without hardcoding disallowed model families.
3. Edit canonical sources only: edit `agents/math-agent.md` and `agents/statement-auditor.md`, then run `uv run --locked python scripts/sync_resources.py` to refresh the 4 portable copies under `skills/*/references/`.
4. Update routing and docs when inventories or headings change (`skills/math-mode/SKILL.md`, `README.md`, `GLOSSARY.md`, `scripts/validate_suite.py`), then run `uv run --locked python scripts/sync_resources.py --check` and `uv run --locked python scripts/validate_suite.py` (including isolated install and all 12 negative calibrations) (`principle-falsifiable-verifier`).
5. Clean prose with `unslop`; if a new top-level skill directory was added and installation is authorized, update symlinks via `scripts/install_symlinks.py` and run `--check-install`.

**Reply:** files changed, problem solved, exact output of `sync_resources.py --check` and `validate_suite.py`, and whether symlinks were updated.
