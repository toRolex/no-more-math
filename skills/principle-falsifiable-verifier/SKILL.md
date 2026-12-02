---
name: principle-falsifiable-verifier
description: Dual-calibrate every verifier from raw parameters with a passing positive case and a syntactically valid, mathematically wrong negative case.
disable-model-invocation: true
---

# Falsifiable Verifier

A verifier that has only ever passed proves nothing. It may ignore key fields, skip core inequalities, or echo the generator's precomputed verdict.

- **Dual-calibrate every check**: run both a real valid witness (exits `0`) and at least one syntactically valid, mathematically wrong negative case (flipped inequality, broken invariant, perturbed constant, missing branch) that fails non-zero at the exact intended condition.
- **Rebuild independently from raw parameters**: reconstruct mathematical objects and invariants directly from problem parameters and witness payloads without reusing solver internals or generator verdict flags.
- **Treat missed negatives as verifier bugs**: if any mathematically wrong negative case passes, fix the verifier and rerun dual calibration before issuing `Certificate` or `Lean Kernel` claims.
