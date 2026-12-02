### Formalize

**Formalize a pinned theorem and Blueprint DAG in Lean 4, enforcing pre-audit statement fidelity, zero-`sorry` builds, axiom whitelist checks, and final blind audit.**

1. **Signature pre-audit (before tactics)**: write Lean 4 definitions and target theorem signatures matching the verbatim statement, then run an isolated read-only subagent (first line `Read <path>/worker.md before anything else.`) with [../references/statement-auditor.md](../references/statement-auditor.md) in **Mode 1** via the `statement auditor` slot. Fix any drift before writing proofs (`principle-statement-fidelity`).
2. **Eliminate `sorry` lemma by lemma**: map the [blueprint.md](blueprint.md) DAG into Lean modules and close leaves in topological order. Delegate independent modules to `math-agent` ([../references/math-agent.md](../references/math-agent.md)) via the `proof, blueprint, formalize` slot (`principle-blueprint-before-tactics`, `principle-sequence-verifiable-units`).
3. **Run the Lean verifier gate**: invoke `create-lean-verifier` (first time) or `maintain-lean-verifier` (updates) to enforce:
   - full `lake build` with zero `sorry`, `admit`, or `sorryAx`;
   - `#print axioms <FullTheoremName>` restricted to `[propext, Classical.choice, Quot.sound]`;
   - explicit `decide` vs `native_decide` trust-boundary audit (per `principle-tier-the-claim`, any `native_decide` / `Lean.ofReduceBool` disqualifies pure `Lean Kernel`; report approved exceptions separately as extended trust boundary);
   - **Mode 2** blind audit via [../references/statement-auditor.md](../references/statement-auditor.md), passing its complete Lean Mode 2 input contract (verbatim problem, final merged signature plus all transitive custom definitions, `lake build` status, `#print axioms`, and `decide`/`native_decide` usage summary; zero proof tactics) (`principle-kernel-over-prose`, `principle-falsifiable-verifier`).
4. **Sync prose and code**: if formalization changed any premise or lemma, run `lemma-blast-radius` to sync prose and code, and record the verified commit SHA and `lean-toolchain`.

**Reply:** Lean theorem paths and signatures, `lake build` and `#print axioms` outputs, `decide`/`native_decide` audit, Mode 2 blind audit verdict, commit SHA and toolchain, and earned Claim Tier (`Lean Kernel` only on clean pass; downgrade with remaining obligations otherwise).
