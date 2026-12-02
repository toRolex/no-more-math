### Explore

**Run cheap probes and competing-mechanism tests to kill bad intuitions and converge on a provable or disprovable claim.**

1. Run `falsify-first` on minimal parameters, degenerate limits, and small exact cases via `uv run` scripts (`principle-falsify-before-proving`, `principle-build-the-lever`).
2. State 2-3 competing mechanisms with their shared premises and design one discriminating object or boundary test that yields different predictions; define the abandon rule first (`principle-exhaust-the-design-space`).
3. Triage any anomalous report on a pinned version and input before acting; classify strictly as `out-of-scope`, `not-reproduced`, `tool-error`, `missing-input`, or `reproduced`. Treat only `reproduced` as candidate evidence.
4. Compare routes on one pre-selected benchmark grid, logging failures, timeouts, and skips alongside hits to eliminate survivorship bias.
5. On repeated stalls against one obstruction, test the shared premise directly (`principle-attack-the-premise`) and call `reframe` for an equivalent representation (dual, spectral, generating-function, combinatorial).
6. Record killed mechanisms and boundary scripts in the Dead-End Ledger, then route to [blueprint.md](blueprint.md), [prove.md](prove.md), [disprove.md](disprove.md), or [research-loop.md](research-loop.md).

**Reply:** observed data with reproducible `uv run` commands and parameter scope, Claim Tier (`Conjecture` or `Numerical` only; `principle-scope-matched-evidence`, `principle-tier-the-claim`), mechanisms eliminated vs surviving, and next route.
