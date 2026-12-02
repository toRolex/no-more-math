### Audit Proof

**Run independent, falsifiable verification against a pinned primary artifact before promoting to `Audited` or `Certificate`.**

1. Pin exact commit SHA, file paths, line ranges, and target claim. Audit only primary originals; fetch originals before judging if handed excerpts or reconstructions (`principle-primary-source-only`).
2. **Gate 1 (Adversarial falsification)**: run `refute` using `refute reviewers` resolved per [../SKILL.md](../SKILL.md) Harness and `~/.agents/model-availability.md` across at least two distinct model families (different from the proof author). Keep only counterexamples or exact logical breakpoints; classify each as `Disproved`, `Unclosed`, or `Missing primary input` (`principle-explicit-obligations`).
3. **Gate 2 (Blind statement audit)**: spawn an isolated read-only subagent (first line `Read <path>/worker.md before anything else.`) with [../references/statement-auditor.md](../references/statement-auditor.md) in **Mode 2** via the `statement auditor` slot, passing only the allowed contract inputs (no proof narrative) (`principle-statement-fidelity`).
4. **Gate 3 (Certificate replay)**: for computational steps, run `create-certificate-verifier` or `maintain-certificate-verifier` to rebuild from raw parameters and dual-calibrate (positive + syntactically valid, mathematically wrong negative) (`principle-falsifiable-verifier`, `principle-kernel-over-prose`). Mark external computations without local artifacts as `External, unverified locally`.
5. **Handle findings**: treat any reviewer-written repair as a separate `Candidate`, never as a pass of the original; on confirmed errors or interface changes, run `lemma-blast-radius` for Minimal Rollback (`principle-minimal-rollback`).

**Reply:** pinned version, results of all three gates (with `file:line` per surviving issue and `Disproved` vs `Unclosed` split), uncovered scope, and maximum earned Claim Tier.
