---
name: principle-tier-the-claim
description: Stamp every mathematical claim with its exact 6-tier Claim Tier and report mathematical correctness separately from literature novelty.
disable-model-invocation: true
---

# Tier the Claim

Assign every mathematical claim its exact Claim Tier; a proof chain inherits the tier of its weakest unverified link.

1. **Conjecture**: heuristic observation or unproved proposition.
2. **Numerical**: finite sweeps, small-case enumeration, or floating-point experiments.
3. **Candidate**: self-consistent draft proof not yet audited from primaries.
4. **Audited**: passed cross-family adversarial review (`refute`) and isolated blind statement audit (`statement-auditor`) with zero open gaps or drift.
5. **Certificate**: independently reconstructed from raw parameters in exact or rigorous interval arithmetic and dual-calibrated (un-replayed external runs are labeled `External, unverified locally` and stay outside this tier).
6. **Lean Kernel**: full `lake build` zero `sorry`, `#print axioms` inside `[propext, Classical.choice, Quot.sound]`, zero `native_decide` / `Lean.ofReduceBool` / `Lean.trustCompiler`, and Mode 2 `statement-auditor` pass. Report any explicitly approved `native_decide` proof separately as `Extended trust boundary (native_decide)`, never as pure `Lean Kernel`.

Report **correctness** (Claim Tier) separately from **literature novelty** (`UNKNOWN` / `KNOWN` / `NEW`, defaulting to `UNKNOWN` until literature is audited).
