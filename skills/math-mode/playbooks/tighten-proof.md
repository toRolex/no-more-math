### Tighten Proof

**Simplify structure, drop redundant premises, unify notation, and close implicit gaps without weakening the theorem.**

1. Pin the baseline proof version and verbatim statement; hold conclusion strength and premise fidelity invariant (`principle-statement-fidelity`, `principle-primary-source-only`).
2. Subtract first: remove dead branches, unused auxiliary constructions, and redundant hypotheses along the Blueprint DAG; flag any unused premise as droppable (`principle-subtract-before-you-add`).
3. Expand every skipped step, degenerate case, limit swap, non-zero denominator, and external theorem precondition. If expansion reveals a real gap, switch to [prove.md](prove.md) or [audit-proof.md](audit-proof.md) (`principle-explicit-obligations`).
4. Unify notation into one symbol table, extract long algebra into named helper lemmas, add one-line motivation at key turns, and clean prose with `unslop` (`principle-teachable-proof`).
5. Run `lemma-blast-radius` for any changed lemma interface or weakened premise; re-run affected audit gates for logic edits (prior audits do not transfer across logic rewrites).

**Reply:** before/after diff summary (deletions, weakened premises, unified symbols, closed gaps), remaining obligations, and verification gates requiring a rerun.
