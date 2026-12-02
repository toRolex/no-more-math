---
name: principle-explicit-obligations
description: Audit proofs for real logical gaps, hidden premises, and unclosed cases rather than scanning for banned words.
disable-model-invocation: true
---

# Explicit Obligations

Judge a proof by whether every logical obligation is closed, not by keyword matching. Fatal bugs hide inside smooth prose, while valid shorthand saves noise.

- **Hunt real gaps**: check hidden assumptions, boundary and degenerate cases, limit/integral swaps, quantifier jumps, and zero denominators or zero-measure sets.
- **State actionable subgoals**: for each gap, specify what is known, what statement is missing, and the exact step blocked.
- **Allow valid mathematical shorthand**: accept justified `WLOG` by verified symmetry and textbook citations whose preconditions are explicitly checked.
- **Reject smooth gaps**: mark any missing logical bridge as unclosed even when the prose avoids phrases like "obviously".
