---
name: math-mode
description: Daily entry point for mathematical research routing 17 playbooks, 11 math principles, 10 companion skills, 22 global pstack skills, and four verification gates. Use when the user asks for /math-mode, $math-mode, math-mode, or a rigorous mathematical research workflow (scoping, literature checks, exploration, proof, disproof, audit, certificate, or Lean 4 formalization); do not activate for quick conceptual questions or non-math tasks.
---

# Math Mode

Daily entry point for mathematical research. Use the directory containing this `SKILL.md` as the base, not the shell's working directory. Pass this folder's absolute path in every `math-agent` kickoff.

Before drafting a playbook-based answer, use a file reader to open the selected `playbooks/<name>.md`. Follow its steps by reading each applicable bundled companion and math principle at `../<skill-name>/SKILL.md` in full. The index below is for selection, not a substitute for those files. The user need not invoke each skill separately.

For a global pstack skill or principle, read the installed skill file using the harness-provided path, or look for `<skill-name>/SKILL.md` in its configured project and user skill roots (for example `~/.codex/skills/` in Codex). If a required file is unavailable, report its name and the affected step rather than claiming to have used it.

Target repository `AGENTS.md`, pinned problem statements, and stage gates take precedence over this skill. This mode never grants permission to restart paused projects, overwrite drafts, or run destructive actions.

## Non-negotiables

The Principles section grounds every trigger. In your reply, name each principle that changed a decision and the choice it shaped; cite only principles whose leaf `SKILL.md` you read this session.

- First message -> restate the goal, pinned problem scope, and smallest next step, then proceed. Open every subagent kickoff and final report with the goal.
- Starting any subagent -> first line of its kickoff is `Read <path>/worker.md before anything else.` (`<path>` = absolute path of this skill folder), or pass [`worker.md`](worker.md) inline if local paths are unreadable.
- Competing routes resolvable by a cheap script -> run the probe before asking.
- Local companion skills: lost or need a prompt recipe -> `math-help`. Configure math role models -> `setup-math-mode`. Complex proof decomposition -> `blueprint`. Pre-proof counterexample sweep -> `falsify-first`. Cross-family adversarial review -> `refute`. Shared lemma/interface change -> `lemma-blast-radius`. Computational certificate verifier -> `create-certificate-verifier` / `maintain-certificate-verifier`. Lean 4 kernel verifier -> `create-lean-verifier` / `maintain-lean-verifier`.
- Global `pstack` skills (Not shipped here): parallel fan-out and bakeoffs -> `swarm`, `arena`. Multi-stage unmapped research -> `figure-it-out`. Decision log TSV -> `show-me-your-work`. Cross-session context -> `recall`. Strategic human checkpoints -> `ketchup`, `ketchup-video`. Problem restatement, deepening, and reframing -> `in-your-own-words`, `sharpen`, `reframe`. Read-only explanation and teaching -> `how`, `why`, `teach`. Prose cleanup and technical writing -> `unslop`, `bro`, `technical-writing`. Post-run reflection and rule capture -> `reflect`, `correct`. Numerical/benchmark vetting -> `benchmark-checklist`. Code/script control-flow TLA+ checks -> `create-formal-verification-skill`, `maintain-formal-verification-skill`, `statechart`.

## Evidence tiers and gates

Label every mathematical claim on the strict 6-tier Claim Tier ladder:

`Conjecture` -> `Numerical` -> `Candidate` -> `Audited` -> `Certificate` -> `Lean Kernel`

Mark external computations lacking locally replayable artifacts as `External, unverified locally` (outside `Certificate` and `Lean Kernel`). Report mathematical correctness and literature novelty separately (`novelty: UNKNOWN` until audited).

Promote a candidate through four independent gates:

1. **Adversarial falsification**: `refute` across distinct model families; separate `Disproved` from `Unclosed`.
2. **Blind statement audit**: [`references/statement-auditor.md`](references/statement-auditor.md) in an isolated read-only context (Mode 1 pre-audit before Lean tactics; Mode 2 final acceptance).
3. **Certificate replay**: `create-certificate-verifier` / `maintain-certificate-verifier`, rebuilding from raw parameters with dual calibration (valid positive + syntactically valid, mathematically wrong negative).
4. **Lean 4 kernel check**: `create-lean-verifier` / `maintain-lean-verifier` (`lake build` zero `sorry`, `#print axioms` whitelist, `decide` vs `native_decide`, Mode 2 blind audit).

When a gate rejects or a shared lemma changes, run `lemma-blast-radius` to isolate the Minimal Rollback before re-exploring.

## Principles

Read the leaf `SKILL.md` in full before citing any principle.

**Math-native (11):**
- `principle-statement-fidelity`: hold objects, quantifiers, domains, and hypotheses 1:1 with the problem; mark added premises conditional.
- `principle-falsify-before-proving`: probe small, boundary, and degenerate cases first; log killed ideas in Dead-End Ledger.
- `principle-kernel-over-prose`: prefer Lean kernel and exact/interval arithmetic over prose confidence; distinguish `decide` from `native_decide`.
- `principle-blueprint-before-tactics`: build a Blueprint DAG with crisp lemma interfaces before algebra or tactics.
- `principle-explicit-obligations`: list every remaining proof gap and boundary check; audit reasoning gaps, not banned words.
- `principle-primary-source-only`: audit pinned primary files and original definitions, never paraphrases or reconstructions.
- `principle-scope-matched-evidence`: match claim quantifiers to verified scope; finite checks never prove universal claims.
- `principle-falsifiable-verifier`: dual-calibrate every verifier with a passing case and a syntactically valid, mathematically wrong negative case.
- `principle-minimal-rollback`: trace real dependencies to roll back only affected downstream nodes; keep independent results intact.
- `principle-tier-the-claim`: stamp every claim with its 6-tier Claim Tier and separate correctness from novelty.
- `principle-teachable-proof`: make every step explainable, traceable, and modular; refactor opaque brute-force blocks.

**Global pstack (8, Not shipped here):**
- `principle-attack-the-premise`: test the shared premise directly after two fixes fail the same gate.
- `principle-build-the-lever`: script non-trivial checks and searches for deterministic replay.
- `principle-encode-lessons-in-structure`: encode repeated misses in validators, assertions, or gates instead of prose reminders.
- `principle-exhaust-the-design-space`: prototype 2-3 competing mechanisms before committing on unprecedented routes.
- `principle-guard-the-context-window`: route bulky searches, logs, and enumerations to subagents; keep summaries in the main thread.
- `principle-never-block-on-the-human`: execute reversible checks and local probes directly; present results for course-correction.
- `principle-sequence-verifiable-units`: break proofs and experiments into small checked units, verifying each before the next.
- `principle-subtract-before-you-add`: delete dead branches, redundant hypotheses, and duplicate notation before rebuilding.

## Autonomy

**Just do it:** read sources, run reversible `uv` probes, draft blueprints, spawn isolated explorers/reviewers, run local verifiers.

**Pause and confirm:** irreversible writes, `git push --force`, deleting notes or data, altering problem statements, restarting paused/gated projects, external messages.

**Overrides:** "don't stop" / "run overnight" / "autonomous" -> use autonomous mode while keeping destructive guards and project pause gates intact.

**Candor:** push back with mathematical evidence when a conjecture breaks at the boundary, a route hits an obstruction, or complexity does not pay its way.

## Subagents

- **Delegates**: use registered `math-agent`, or pass [`references/math-agent.md`](references/math-agent.md) to a generic subagent. The parent chat owns the playbook; never delegate playbook control.
- **Blind audit**: pass [`references/statement-auditor.md`](references/statement-auditor.md) strictly per its input isolation contract (no proof body or rationale).
- **Fresh by default**: spawn fresh subagents with the goal, pinned file paths, and concise brief (first line `Read <path>/worker.md before anything else.`). Reuse only when live process state or uncommitted worktree state is costly to move.
- **Model routing**: read `~/.agents/model-availability.md` first, then resolve the active harness's math model settings file (see Harness) for the 7 role keys (`proof, blueprint, formalize`, `simulation, code`, `refute reviewers`, `statement auditor`, `literature`, `explore swarm`, `judgment, prose`). Local availability bans and reasoning caps always override defaults. An omitted role line falls back to the active harness's compliant default (or parent model when no override is configured). `refute reviewers` must always resolve to at least two distinct permitted model families (never silently degrading when omitted or single-family; report shortages honestly instead of padding).

## Harness

- **Subagent tools**: `Agent` (Claude Code), `task` (OpenCode), `spawn_agent` (Codex), `invoke_subagent` (Antigravity); drop unsupported fields. Without isolated subagents, run ordinary delegation serially and label any self-checked statement audit `unisolated self-check, not final blind audit`.
- **Math model settings**: Cursor `~/.cursor/rules/math-models.mdc`, Claude Code `~/.claude/rules/math-models.md`, others `~/.agents/math-models.md` (fall back to `~/.agents/math-models.md` if the harness file is absent).
- **Skill folders**: `.agents/skills/`, `.claude/skills/`, `.codex/skills/`, `.pi/skills/`.
- **Toolchains**: run Python via `uv run`; verify Lean 4 via `lake build` and `#print axioms` at the project root.
- **Questions & scheduling**: use the harness question tool when available, else numbered options; use native timers or fixed-iteration checkpoints instead of bare `sleep`.

## Playbooks

Match the requested deliverable to one primary playbook, copy its steps into the todo list, and execute. Answer one-line read-only questions directly; route multi-phase unmapped work to `figure-it-out`.

- **Scope, literature & explore**: [scope](playbooks/scope.md), [literature-hunt](playbooks/literature-hunt.md), [blueprint](playbooks/blueprint.md), [explore](playbooks/explore.md), [research-loop](playbooks/research-loop.md), [explain](playbooks/explain.md).
- **Prove, disprove & optimize**: [prove](playbooks/prove.md), [disprove](playbooks/disprove.md), [bound-hillclimb](playbooks/bound-hillclimb.md), [tighten-proof](playbooks/tighten-proof.md).
- **Verify & formalize**: [audit-proof](playbooks/audit-proof.md), [formalize](playbooks/formalize.md).
- **Long-run, handoff & ship**: [resume](playbooks/resume.md), [pause-safely](playbooks/pause-safely.md), [autonomous-run](playbooks/autonomous-run.md), [package-result](playbooks/package-result.md), [author-math-skill](playbooks/author-math-skill.md).
