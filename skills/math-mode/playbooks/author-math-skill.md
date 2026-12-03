### Author Math Skill

**Add or refine skills, playbooks, principles, or agent prompts in `no-more-math` with zero drift and green black-box validation.**

1. Check necessity first: confirm the gap is not already covered by local skills or the 22 global `pstack` skills (`Not shipped here`). Prefer tightening an existing playbook or adding a validator negative test over creating a redundant skill; verify zero name collisions with `fleet` presets (`principle-subtract-before-you-add`, `principle-encode-lessons-in-structure`).
2. Match the skill directory name in flat YAML frontmatter and give it a one-line description. Only `math-mode` and `setup-math-mode` keep the default invocation policy and have no Codex sidecar. For every other skill, set `disable-model-invocation: true` and copy the policy-only `agents/openai.yaml` from `blueprint` (`policy.allow_implicit_invocation: false`). Route companions by reading `../<skill-name>/SKILL.md` from the selected skill, not by relying on implicit invocation. Keep relative Markdown links inside their package and follow `~/.agents/model-availability.md`.
3. Edit canonical sources only: edit `agents/math-agent.md` and `agents/statement-auditor.md`, then run `uv run --locked python scripts/sync_resources.py` to refresh the 4 portable copies under `skills/*/references/`.
4. Update routing and docs when inventories or headings change (`skills/math-mode/SKILL.md`, `README.md`, `GLOSSARY.md`, `scripts/validate_suite.py`), then run `uv run --locked python scripts/sync_resources.py --check` and `uv run --locked python scripts/validate_suite.py` (including isolated install and all negative calibrations) (`principle-falsifiable-verifier`).
5. Clean prose with `unslop`; if a new top-level skill directory was added and installation is authorized, update symlinks via `scripts/install_symlinks.py` and run `--check-install`.

**Reply:** files changed, problem solved, exact output of `sync_resources.py --check` and `validate_suite.py`, and whether symlinks were updated.
