### Package Result

**Package verified mathematical results into a Claim-Tiered, reproducible, teachable deliverable without overclaiming.**

1. Stamp every theorem, lemma, counterexample, and bound with its exact 6-tier Claim Tier backed by primary evidence paths; mark unverified external computations `External, unverified locally`; report correctness and literature novelty separately (`novelty: UNKNOWN` unless [literature-hunt.md](literature-hunt.md) audited it) (`principle-tier-the-claim`, `principle-scope-matched-evidence`).
2. Organize the proof along the final Blueprint DAG: lead with core intuition and dependency structure, follow with unified notation and traceable steps, and list remaining conditions and uncovered domains (`principle-teachable-proof`, `principle-explicit-obligations`).
3. Assemble a verified replay manifest: exact file paths, Git commit SHA, Python/`uv` and Lean/Mathlib versions, and single-command replay invocations (`verify-*`, `lake build`, `#print axioms`, dual-calibration outputs) confirmed working in this session (`principle-kernel-over-prose`).
4. Attach a concise Dead-End Ledger summary and decision-log pointers so readers see why dead routes fail.
5. Polish prose with `unslop` and `technical-writing` (optionally `bro`), keeping statements concise, objective, and free of em dashes.

**Reply:** pinned statement, Claim Tier summary table (correctness vs novelty), teachable proof/counterexample chain, verified replay manifest, uncovered scope and external notices, and Dead-End Ledger pointers.
