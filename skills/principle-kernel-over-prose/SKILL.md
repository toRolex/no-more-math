---
name: principle-kernel-over-prose
description: Prefer Lean 4 kernel checks and exact or interval arithmetic over prose confidence, distinguishing decide from native_decide.
disable-model-invocation: true
---

# Kernel Over Prose

Offload mechanical algebra, case splits, bounds, and type checking to the Lean 4 kernel, exact rational/integer arithmetic, or rigorous interval arithmetic. Confident prose never substitutes for machine verification.

- **Exact over float**: verify algebraic identities and tight inequalities with exact or rigorous interval arithmetic rather than floating-point proximity.
- **Separate `decide` from `native_decide`**: `decide` reduces inside the Lean kernel; `native_decide` trusts the compiler and runtime evaluator (`Lean.ofReduceBool`).
- **Disclose trust expansions**: label any `native_decide`, custom `axiom`, external CAS output, or unverified script as an explicit extra trust assumption outside pure kernel proofs.
- **Keep gaps visible**: mark uncomputed steps as open obligations instead of smoothing over them in prose.
