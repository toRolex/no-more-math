---
name: blueprint
description: "Blueprint DAG decomposition for complex mathematical proofs. Use for /blueprint, decomposing a multi-lemma theorem before algebra or Lean tactics, or mapping lemma dependencies and falsification checkpoints."
disable-model-invocation: true
---

# Blueprint

Build a verifiable Tao-style Blueprint DAG before writing long derivations, large computations, or Lean 4 tactics. Grounds: `principle-blueprint-before-tactics`, `principle-statement-fidelity`, `principle-explicit-obligations`, `principle-teachable-proof`, `principle-primary-source-only`.

## Steps

1. **Read primaries first.** Load the verbatim problem statement, existing notation tables, proved lemmas, and Dead-End Ledger. If the target statement is ambiguous, stop and resolve scope before blueprinting.
2. **Pin anchors (`T0`).** Write a symbol/domain table and the verbatim root theorem `T0` with source `file:line`, explicit hypotheses, quantifier order, and exact conclusion. List any implicit convention separately as "assumptions to confirm".
3. **Factor `T0` into an acyclic Blueprint DAG.** Decompose top-down into micro-lemmas each verifiable by one worker or short check. Ensure every upstream `Outputs` matches downstream `Inputs` verbatim (insert glue lemmas or mark gaps explicitly). Record 7 fields per node:
   - `ID` (`D1`, `L1`, `C1`, `T0`), `Statement`, `Inputs`, `Outputs`, `Status` (`PROVED` / `CANDIDATE` / `OPEN_OBLIGATION` / `EXTERNAL_DEP` / `BLOCKED`), `Claim Tier`, `Verification Target` (`refute` / `create-certificate-verifier` / `create-lean-verifier`).
4. **Rank risk and external dependencies.** Mark the critical path and top 1-3 bottleneck nodes most likely to fail at boundaries. For every `EXTERNAL_DEP`, record the primary paper's exact preconditions and check whether the blueprint satisfies each (unverified citations stay `OPEN_OBLIGATION`).
5. **Attach falsification checkpoints.** Bind a cheap `falsify-first` probe (small `N`, boundary/degenerate case, exact rational/symbolic sample) and an explicit prune rule (local interface swap vs full route kill into Dead-End Ledger) to each high-risk node.
6. **Self-check before handoff.** Verify acyclicity, closure (leaves + `EXTERNAL_DEP` entail `T0` with zero hidden jumps), 1:1 fidelity of `T0` to the original problem, and actionable first probes.

**Reply:** pinned `T0` and symbol table, Blueprint DAG (dependency list or Mermaid `flowchart TD`), 7-field node table, critical path and top risk nodes, falsification checkpoints, and topological execution order.
