### Literature Hunt

**Check prior art across languages and verify original theorem hypotheses before proving or borrowing results.**

1. Extract cross-lingual search fingerprints: objects, invariants, aliases, small-case sequences (e.g. OEIS), boundary parameters, and English/Chinese/Russian (and French/German when relevant) terms.
2. Resolve the `literature` slot per [../SKILL.md](../SKILL.md) Harness and `~/.agents/model-availability.md`. For wide coverage, fan out via `swarm` by language or subfield (each worker opens with `Read <path>/worker.md before anything else.`); pass an explicit model slug to override `swarm` defaults, omit it for `auto` / `inherit-parent`, or dispatch isolated workers directly if the runner ignores overrides.
3. Trace every candidate hit to its primary paper, monograph theorem number, and errata status (`principle-primary-source-only`); reject secondary summaries as proof premises.
4. Build a clause-by-clause comparison (`Problem vs Literature`: definitions, dimension/regularity, quantifier strength, boundary cases, errata); mark any missing hypothesis as requiring a bridge lemma (`principle-statement-fidelity`, `principle-explicit-obligations`).
5. Decide impact: stop with primary citations if already solved or refuted; freeze usable lemmas for [blueprint.md](blueprint.md) or [prove.md](prove.md); if nothing matches, report searched queries/languages and keep `novelty: UNKNOWN` (`principle-tier-the-claim`).

**Reply:** structured hit table (primary source, hypothesis alignment, usability, errata), uncovered search scope, novelty status, and next route.
