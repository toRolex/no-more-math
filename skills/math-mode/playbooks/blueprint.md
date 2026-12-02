### Blueprint

**Decompose a non-trivial theorem into a Tao-style Blueprint DAG before writing algebra or Lean tactics.**

1. Pin the exact root theorem `T0` from primary sources (run [scope.md](scope.md) first if ambiguous) (`principle-statement-fidelity`).
2. Run `blueprint` to factor `T0` top-down into verifiable micro-lemmas, recording for each node: ID, exact Statement, Inputs, Outputs, Status, Claim Tier, and Verification Target.
3. Flag the critical path and top 1-3 highest-risk bottleneck nodes; attach a cheap `falsify-first` / [disprove.md](disprove.md) checkpoint to each before building peripheral lemmas (`principle-blueprint-before-tactics`, `principle-falsify-before-proving`).
4. Verify acyclicity and close interface gaps: surface every boundary condition, constant conversion, and external theorem precondition as explicit obligations (`principle-explicit-obligations`).
5. Order the DAG into verifiable units, marking disjoint branches safe for parallel work vs serial dependencies (`principle-sequence-verifiable-units`).

**Reply:** pinned `T0`, acyclic Blueprint DAG and node table, top risk nodes with falsification probes, and topological execution order for [prove.md](prove.md), [research-loop.md](research-loop.md), or [formalize.md](formalize.md).
