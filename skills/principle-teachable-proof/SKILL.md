---
name: principle-teachable-proof
description: Structure proofs and Lean scripts so every step is explainable, traceable, and modular rather than an opaque brute-force block.
disable-model-invocation: true
---

# Teachable Proof

A proof carries mathematical understanding, not just an exit code `0`. Another mathematician should follow the core mechanism, trace every step, and teach it clearly.

- **Lead with the mechanism**: state the key invariant, construction, obstruction, or reduction before algebra or tactic details.
- **Keep every step traceable**: point each transition to a named definition, lemma, or premise with zero unmotivated magic constants.
- **Isolate mechanical calculations**: factor heavy algebra or case enumerations into clearly named helper lemmas so the main chain stays readable.
- **Refactor brute-force blocks**: split long opaque tactic dumps or copy-pasted case splits into modular lemmas before shipping.
