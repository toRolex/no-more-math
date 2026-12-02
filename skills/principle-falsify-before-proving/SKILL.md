---
name: principle-falsify-before-proving
description: Probe small cases, boundaries, and degenerate limits for counterexamples before investing in long proofs, logging killed ideas in Dead-End Ledger.
disable-model-invocation: true
---

# Falsify Before Proving

Try to break a conjecture or bottleneck lemma cheaply before writing a long proof or Lean formalization. Two minutes of refutation beats two hours proving a false claim.

- **Probe cheap cases first**: test minimal parameters (`n = 0, 1, 2`), degenerate limits, boundary equalities, and symmetry-breaking perturbations with short exact scripts.
- **Test intermediate lemmas too**: probe key constructions and strengthened induction hypotheses, not only the root theorem.
- **Assetize dead ends**: log every refuted claim, failed construction, and structural obstruction in Dead-End Ledger with the exact statement, witness, and failing parameter regime so later threads never repeat it.
