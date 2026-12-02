---
name: principle-blueprint-before-tactics
description: Build a Blueprint DAG with pinned definitions and lemma interfaces before writing long algebra or Lean 4 tactics.
disable-model-invocation: true
---

# Blueprint Before Tactics

Map the mathematical dependency structure before grinding through algebra or Lean tactics. Catch structural incompatibilities at the interface level.

- **Pin definitions first**: fix core objects, invariants, and types before deriving downstream steps.
- **Build an acyclic Blueprint DAG**: factor the main theorem into single-responsibility micro-lemmas with explicit inputs and outputs.
- **Verify leaf by leaf**: prove and check lemmas in topological order so failures stay localized.
- **Pause and refactor on sprawl**: when one proof block balloons or thrashes, stop writing tactics and re-cut the lemma boundaries in the blueprint.
