---
name: principle-statement-fidelity
description: Keep the final theorem or Lean signature semantically 1:1 with the original problem statement.
disable-model-invocation: true
---

# Statement Fidelity

Keep every proved statement and Lean 4 formalization semantically 1:1 with the verbatim original problem. A clean proof of a silently weakened statement solves the wrong problem.

Check four drift points before declaring done:
- **Quantifiers**: verify nesting order, scope, and constant dependence (uniform vs pointwise).
- **Definitions**: reuse the problem's exact definitions rather than smoother or stricter substitutes.
- **Boundaries**: preserve original domains, endpoint inclusivity (`n >= 1` vs `n >= 2`, open vs closed, zero-measure/zero-denominator cases) without adding "sufficiently large" or "general position".
- **Explicit revisions**: when the original claim is false or missing a hypothesis, report a counterexample or label the result explicitly as a conditional theorem.
