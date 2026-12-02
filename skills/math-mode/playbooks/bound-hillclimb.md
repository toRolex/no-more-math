### Bound Hillclimb

**Tighten a constant, inequality exponent, search bound, or parameterized construction scientifically: frozen exact harness, single-mechanism hypotheses, and zero-regression keeps.**

1. Fix one optimization metric, improvement direction, non-negotiable mathematical validity gate (exact or rigorous interval arithmetic), checkable stop predicate (target + attempt floor), and reproducible baseline.
2. Build and freeze a one-command `uv run` evaluation and validity harness vetted with `benchmark-checklist` (printing metric, validity status, and work count). Dual-calibrate it with a valid case and a constraint-breaking negative case before freezing (`principle-build-the-lever`, `principle-falsifiable-verifier`).
3. Open `decision.tsv` via `show-me-your-work` (`id`, `hypothesis`, `change`, `before`, `after`, `delta`, `validity_gate`, `verdict`, `note`) and read it before each attempt.
4. Loop one clear mathematical mechanism per iteration (fan out independent mechanisms via `explore swarm` or `simulation, code` in disjoint paths, each opening with `Read <path>/worker.md before anything else.`):
   - Measure before/after on the frozen harness.
   - Keep only changes that pass the exact validity gate and improve the metric past noise; revert all others cleanly and log every attempt in `decision.tsv` and Dead-End Ledger (`principle-sequence-verifiable-units`).
5. On consecutive rejects, question the construction family (`principle-attack-the-premise`) or switch representation via `reframe`; stop when the predicate is met or remaining gains are marginal.
6. Certify the winning bound/construction with `create-certificate-verifier` so floating-point optimism never enters the final claim (`principle-kernel-over-prose`).

**Reply:** metric and validity gate, baseline to final delta, iterations (kept vs reverted), one-line mechanism per kept change, `decision.tsv` path, Claim Tier (`Numerical` or `Certificate`), and best untried idea.
