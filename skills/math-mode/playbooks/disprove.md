### Disprove

**Construct an explicit witness satisfying every hypothesis while violating the conclusion, then verify it independently with exact arithmetic.**

1. Copy every domain constraint, regularity premise, quantifier order, and negated conclusion verbatim from primary sources (`principle-statement-fidelity`, `principle-primary-source-only`).
2. Search in rising cost via `falsify-first`: minimal/degenerate parameters (`n = 0, 1, 2`, zero, boundary equality), structured small-family sweeps, then `uv run` exact-arithmetic, symbolic, or SAT/SMT solvers (`principle-falsify-before-proving`, `principle-build-the-lever`).
3. Verify any candidate witness `x*` on both sides with a script decoupled from search: confirm every explicit and implicit premise `H(x*)` holds, and confirm `\neg C(x*)` holds in exact rational/symbolic/interval arithmetic rather than floating-point noise (`principle-kernel-over-prose`, `principle-scope-matched-evidence`).
4. Promote computational witnesses to a replayable verifier via `create-certificate-verifier`, or formalize via [formalize.md](formalize.md) when required.
5. On a confirmed counterexample to a shared lemma, run `lemma-blast-radius` and log the witness in the Dead-End Ledger. If budget expires with no hit, record "no counterexample found in scope R and budget B" without claiming truth.

**Reply:** explicit minimal witness (or searched scope/budget), clause-by-clause premise check, exact replay output and `uv run` command, Claim Tier, and Dead-End Ledger entry.
