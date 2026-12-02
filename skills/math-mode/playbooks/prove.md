### Prove

**Produce a verified proof: prove short arguments directly, blueprint long proofs into checked lemmas, then promote through the four gates.**

1. Pin the verbatim statement, hypotheses, quantifiers, and target Claim Tier ([scope.md](scope.md) if ambiguous). Unless a 1-3 step proof is immediate, run `falsify-first` on boundary and degenerate cases first (`principle-statement-fidelity`, `principle-falsify-before-proving`).
2. Route by size:
   - **Short proof (1-3 steps, no shared lemmas)**: write the full derivation citing every premise and external theorem, verify edge cases, and jump to step 5.
   - **Long proof**: build the Blueprint DAG via [blueprint.md](blueprint.md) (or [research-loop.md](research-loop.md) for competing routes) (`principle-blueprint-before-tactics`).
3. Prove one lemma at a time along the DAG (highest-risk bottleneck first). After each lemma, list proved dependencies, remaining obligations, and exact `uv run` scripts for any computational step (`principle-sequence-verifiable-units`, `principle-explicit-obligations`, `principle-kernel-over-prose`).
4. Handle obstructions cleanly: mark results needing extra premises as conditional; run `lemma-blast-radius` after any shared-lemma change (`principle-minimal-rollback`); after two failed fixes on one premise, test the premise or switch to [disprove.md](disprove.md) (`principle-attack-the-premise`).
5. Promote the closed `Candidate` through [audit-proof.md](audit-proof.md) and, if targeted, [formalize.md](formalize.md).
6. If budget ends before closure, hand off via [pause-safely.md](pause-safely.md) with verified lemmas and the first unproved step.

**Reply:** proof or verified lemma set, exact Claim Tier (`Candidate` max until audited), any added premises or external unverified steps, and next gate.
