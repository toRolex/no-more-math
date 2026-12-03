---
name: falsify-first
description: "Falsify-first counterexample search before long proofs. Use for /falsify-first, probing a conjecture or bottleneck lemma on small/boundary/degenerate cases, or running exact/SMT refutation sweeps."
disable-model-invocation: true
---

# Falsify First

Assume a conjecture or bottleneck lemma may be false and try to break it cheaply before investing in long proofs or Lean formalization. Grounds: `principle-falsify-before-proving`, `principle-kernel-over-prose`, `principle-scope-matched-evidence`, `principle-tier-the-claim`.

Run all Python probes via `uv run` with fixed, printed random seeds. Treat floating-point anomalies as leads only; every counterexample requires exact arithmetic confirmation. Passing a finite sweep yields at most `Numerical` tier within the tested scope.

## Steps

1. **Split premises and target.** Read the primary statement and extract the full hypothesis set `H` (domains, regularity, lower bounds, symmetries) and target conclusion `C`. Resolve ambiguous premises before running searches so you do not generate out-of-scope false counterexamples.
2. **Probe in four rising-cost layers** within a fixed time/compute budget, stopping on the first candidate hit:
   - **Layer 1 (seconds)**: boundary and degenerate cases (`n = 0, 1, 2, 3`, empty/zero/singular objects, repeated roots, equality boundaries, `0 / +-1 / inf` limits, low-dimension degeneracies).
   - **Layer 2 (seconds-minutes)**: exhaustive exact sweeps over small integer grids, small-denominator rationals, finite fields, small graphs/meshes, or low-degree polynomials.
   - **Layer 3 (minutes)**: random, adversarial-perturbation, and optimization searches minimizing the conclusion's safety margin.
   - **Layer 4 (as needed)**: exact symbolic (`fractions`, `sympy`), rigorous interval (`mpmath.iv`), or SAT/SMT (`z3`) solving of `H /\ ~C`.
3. **Promote candidate hits strictly.** Before declaring a counterexample `x*`:
   - verify every explicit and implicit premise in `H(x*)`;
   - recheck `H(x*) /\ ~C(x*)` in a separate exact-arithmetic/symbolic script using explicit `if` checks (never `assert`) and print exact discrepancies;
   - shrink `x*` to a minimal human-readable witness with a single `uv run` replay command (hand off to `refute` or `create-certificate-verifier` for formal delivery).
4. **Capture near-misses and Dead-End Ledger entries.** Record the exact coverage matrix (parameter bounds, families, sample count, seed, command), tight near-miss extremizers, and structured Dead-End Ledger entries for any killed conjecture, construction, or strengthened lemma.

**Reply:** probed target (`H` and `C`), verdict (`CONFIRMED_COUNTEREXAMPLE` / `NEAR_MISS_OR_BOUNDARY_CONSTRAINT` / `NO_COUNTEREXAMPLE_IN_SCOPE` capped at `Numerical`), exact coverage and `uv run` replay command, witness or near-miss summary, and Dead-End Ledger entry.
