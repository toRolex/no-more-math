---
name: maintain-lean-verifier
description: "Maintain a project-local verify-lean-<target>/ Lean 4 verifier after manuscript, lemma, or Lean edits, separating proof/API drift from silent statement weakening. Use for /maintain-lean-verifier or re-syncing Lean 4 acceptance gates."
disable-model-invocation: true
---

# Maintain Lean Verifier

Keep a project-local `verify-lean-<target>/` skill aligned with both manuscript and Lean sources, catching silent statement weakening, unauthorized axioms, and undisclosed `native_decide` expansions. Grounds: `principle-statement-fidelity`, `principle-kernel-over-prose`, `principle-falsifiable-verifier`, `principle-minimal-rollback`.

## Outcomes

Report exactly one outcome:
- **`in-sync`**: zero substantive drift on either side since `sync_commit`; full `lake build`, axiom whitelist, `decide`/`native_decide` audit, and blind audit pass.
- **`updated`**: proof/API upgrades or documented manuscript revisions updated the verifier, all kernel gates and blind audit pass, and `sync_commit` advanced.
- **`semantic-drift-or-broken`**: unauthorized statement weakening, swapped premises, new `sorry`/custom axiom, unapproved `native_decide`, or build failure (real formalization defect; hold `sync_commit`).
- **`blocked`**: missing toolchain/cache, broken dependencies, or unclear prose-to-Lean mapping prevents checking (hold `sync_commit`).

## Edit scope

Edit only `<skills>/verify-lean-<target>/` and its scripts. Never alter manuscript theorems, weaken Lean signatures, loosen the axiom whitelist, or silently accept `native_decide`.

## Steps

1. **Locate verifier and read baseline.** Find `verify-lean-<target>/` in `.agents/skills/`, `.cursor/skills/`, `.claude/skills/`, or `.pi/skills/` (ask if multiple; point to `/create-lean-verifier` if absent). Read `sync_commit` (default to verifier's last commit if absent and note it), `lean-toolchain`, covered manuscript and Lean files, theorem names, axiom whitelist, and `native_decide` policy.
2. **Audit both sides since `sync_commit`.** Diff manuscript prose (problem statement, hypotheses, definitions, bounds) and Lean code (`lean-toolchain`, `lakefile.*`, theorem signatures, transitive custom definitions, imports, proof bodies, `decide`/`native_decide`). Separate:
   - **Proof/API drift**: signatures and semantic definitions unchanged; only tactics, Mathlib API names, toolchain, or module paths changed.
   - **Silent statement weakening / semantic drift**: added premises, narrowed quantifiers, relaxed bounds, degenerate predicates, or manuscript strengthened while Lean stayed weaker.
3. **Rerun all kernel gates** without skipping: full `lake build` zero `sorry`/`admit`/`sorryAx`; `#print axioms` against `[propext, Classical.choice, Quot.sound]`; `decide` vs `native_decide` scan (`Lean.ofReduceBool` / `Lean.trustCompiler`).
4. **Rerun blind statement audit ([statement-auditor](references/statement-auditor.md), Mode 2).**
   - **Mandatory** whenever manuscript theorems/definitions changed OR target Lean signatures or any transitive custom definition affecting statement semantics changed. Pass only Mode 2 contract inputs (zero proof body or commit rationale).
   - **Narrow exemption**: skip only when manuscript prose has zero diff AND target Lean signatures plus all transitive semantic definitions are verified verbatim zero-diff (pure tactic edits); record "signature and transitive definitions zero-diff" explicitly. If uncertain about transitive definitions, run the blind audit. Kernel gates in step 3 always run.
5. **Classify failures and trace impact.** On semantic drift, unauthorized axioms/trust expansion, or build failure, return `semantic-drift-or-broken` with before/after signatures, audit findings, or compiler errors, hold `sync_commit`, and suggest `/lemma-blast-radius` if a shared lemma or definition changed.
6. **Cold-verify before advancing `sync_commit` (only on `in-sync` or `updated`).** Update `lean-toolchain`, covered files, and theorem names in `SKILL.md` (holding `sync_commit`); if the check script changed, rerun negative calibration (`sorry` or extra axiom), confirm each negative fails non-zero at the intended check, and clean temp edits; execute the updated gate command cold; advance `sync_commit` only after cold replay and any applicable negative calibration pass.

**Reply:** outcome, two-sided diff summary (`Proof/API drift` vs `Silent statement weakening`), kernel gate outputs (`lake build`, `#print axioms`, `decide`/`native_decide`), blind-audit status and verdict, `sync_commit` status, and any `lemma-blast-radius` follow-up.
