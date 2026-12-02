---
name: principle-scope-matched-evidence
description: Match every claim's quantifiers to the exact verified domain, keeping finite sweeps and unverified external computations bounded.
disable-model-invocation: true
---

# Scope-Matched Evidence

Claim only the exact domain your evidence covers. Presenting a finite sweep as a universal theorem is the subtlest form of mathematical overclaiming.

- **Keep finite checks finite**: sweeps up to `n <= 10^6` or finite grids justify "holds in the checked range", never universal quantification over all `n`.
- **Keep trends heuristic**: empirical fits and sampled asymptotics motivate conjectures without proving bounds or existence.
- **Label unverified external runs**: mark external tables, databases, or un-replayed SAT/CAS outputs as `External, unverified locally`.
- **Shrink claims with scope**: whenever hypotheses tighten or domains narrow, tighten the theorem statement immediately to match.
