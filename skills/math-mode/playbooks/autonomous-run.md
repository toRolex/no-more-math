### Autonomous Run

**Drive authorized long-running or overnight research toward a machine-checkable stop predicate with TSV audit logs, periodic briefs, and hard budget bounds.**

1. Lock the machine-checkable exit predicate (e.g., Lean 4 zero `sorry` + clean axioms + blind audit; replay-verified counterexample; exact-certified bound `C < C_0`), hard round/concurrency/time budgets, and repository `AGENTS.md` stage gates.
2. Initialize `decision.tsv` via `show-me-your-work` (`iter`, `branch`, `action`, `verifier_result`, `claim_tier`, `verdict`, `artifact_path`) alongside Dead-End Ledger. Use native scheduling or fixed-iteration batches instead of bare `sleep` loops.
3. Loop in verifiable increments ([research-loop.md](research-loop.md), [bound-hillclimb.md](bound-hillclimb.md), or [formalize.md](formalize.md)), ending every slice with a real verifier gate: keep only net-progress green changes; revert regressions cleanly and log every failure in `decision.tsv` and Dead-End Ledger (`principle-sequence-verifiable-units`, `principle-never-block-on-the-human`, `principle-guard-the-context-window`).
4. Write a concise `ketchup` summary at agreed intervals or major forks (progress, Claim Tier shifts, Dead-End Ledger additions, remaining budget).
5. Break plateaus by testing shared premises (`principle-attack-the-premise`), invoking `reframe`, or checking [literature-hunt.md](literature-hunt.md). When blocked by a real obstruction or budget exhaustion, keep the stop predicate intact and exit via [pause-safely.md](pause-safely.md).
6. Fix script or tooling defects autonomously within authorization; stop immediately before irreversible writes, `git push --force`, altering problem statements, or touching paused projects.

**Reply:** initial predicate vs final state, rounds and budget used, kept vs reverted changes, Claim Tier, `decision.tsv` / `ketchup` / Dead-End Ledger paths, and handoff to [package-result.md](package-result.md) or [pause-safely.md](pause-safely.md).
