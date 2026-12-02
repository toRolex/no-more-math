---
name: setup-math-mode
description: Configure no-more-math per-role model routing and reasoning budget in math-models.md. Use for /setup-math-mode, setting mathematical agent models, or adjusting math research reasoning budgets.
---

# Setup Math Mode

Write the user's dedicated mathematical model settings file (separate from `pstack-models.md`) using the single harness-path and 7-role contract defined in `math-mode` Harness and Subagents (YAML frontmatter only for Cursor `.mdc`).

"The write target" below is the active harness's path from `math-mode` Harness; "the baseline file" is the write target if present, else `~/.agents/math-models.md` when present (matching runtime fallback). Omitting a role line falls back to the active harness's compliant default per `math-mode` Subagents (`refute reviewers` always requires at least two distinct permitted model families).

## Pre-write safety gate

Check the write target before reading/editing and recheck right before writing:
1. If the write target is a symlink or externally managed rule (e.g. fleet-managed), report its real target and source and stop without overwriting or writing through the symlink.
2. If the baseline file is a hand-maintained `# budget: dynamic` policy, read it in full and confirm with the user which lines to keep or edit rather than flattening it to a static budget.

## Steps

1. **Read local model policy first.** Read `~/.agents/model-availability.md` if present. Its disallowed model families, provider restrictions, and per-model reasoning-effort caps override all defaults and never appear as defaults or fallbacks.
2. **Detect available models.** Enumerate real model slugs callable by subagents in this session (preferring any harness models CLI/API). If undetectable, ask the user to paste available slugs. Confirm every real slug before writing it; `inherit-parent` and `auto` are always valid aliases (run on parent model, omit `model`).
3. **Load current baseline.** Read the baseline file (write target if it exists, otherwise the runtime fallback `~/.agents/math-models.md` if it exists; note explicitly when seeding a new write target from the fallback). Keep valid user choices; flag unavailable or policy-disallowed entries explicitly for replacement rather than substituting silently. If neither exists, draft recommendations from detected compliant slugs.
4. **Choose budget and map the 7 exact role keys.** Ask via the harness question tool (noting any existing setting):
   - **Budget**: `dynamic` (recommended, default `medium`; `low` quick probes, `medium` standard work, `high` hard proofs/gates, `xhigh` rare explicit autonomous runs below interface max), `large`, `medium`, or `small` (all capped by `~/.agents/model-availability.md`).
   - **Roles**:
     - `proof, blueprint, formalize` (single): proof creativity, Blueprint DAG, Lean 4 strategy.
     - `simulation, code` (single): small sweeps, numerical/symbolic/SMT scripts, certificate verifiers.
     - `refute reviewers` (**comma-separated list, >= 2 distinct model families**): independent adversarial review panel.
     - `statement auditor` (single): blind statement equivalence check (prefer a different family from `proof, blueprint, formalize`).
     - `literature` (single): cross-lingual (EN/ZH/RU) and obscure literature retrieval.
     - `explore swarm` (single): default worker model for `research-loop` fan-out.
     - `judgment, prose` (single): council pruning, Claim Tier synthesis, teachable writeups.
5. **Validate before write.** Confirm every real slug is detected, permitted by `~/.agents/model-availability.md`, and within effort caps; confirm `refute reviewers` spans at least two distinct real model families (warn if aliases obscure family diversity); confirm the other 6 keys hold single values; recheck symlink/managed status.
6. **Write idempotently.** Rewrite the full file. Include the YAML frontmatter only for Cursor `.mdc`; omit it elsewhere. Replace example slugs with user-confirmed detected slugs:

```text
---
description: no-more-math per-role mathematical model choices (overrides skill defaults)
alwaysApply: true
---
# no-more-math model configuration. One line per role; comma-separated values are model lists.
# Separate from software-engineering pstack-models.md; honor ~/.agents/model-availability.md caps and bans.
# `inherit-parent` / `auto` inherits the parent model; delete a line to fall back to the active harness's compliant default per math-mode Subagents.
# budget: dynamic (default medium)
# refute reviewers must span at least two distinct model families.

proof, blueprint, formalize: <confirmed-slug>
simulation, code: <confirmed-slug>
refute reviewers: <family-a-slug>, <family-b-slug>
statement auditor: <confirmed-slug>
literature: <confirmed-slug>
explore swarm: <confirmed-slug>
judgment, prose: <confirmed-slug>
```

7. **Confirm activation.** Report the written file path and all 7 role mappings. Note that Cursor and Claude Code load updated rules in new sessions; other harnesses read the file directly when resolving math roles.
8. **Offer missing project verifiers (once each, no pushing):**
   - If the workspace has computational scripts/witnesses but no `verify-*` skill, offer `/create-certificate-verifier` once.
   - If the workspace has `lakefile.lean` or `lakefile.toml` but no `verify-lean-*` skill, offer `/create-lean-verifier` once.
