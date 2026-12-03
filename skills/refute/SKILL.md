---
name: refute
description: "Cross-family adversarial review of pinned mathematical proofs or counterexamples. Use for /refute, adversarial proof audit, hunting counterexamples or exact logical breakpoints, or separating Disproved from Unclosed."
disable-model-invocation: true
---

# Refute

Adversaries from distinct model families try to break a candidate proof, counterexample, or manuscript from pinned primary sources. Report verified substantive objections only; edit no proofs. Grounds: `principle-primary-source-only`, `principle-explicit-obligations`, `principle-statement-fidelity`, `principle-tier-the-claim`.

## Frame

Pin the verbatim target claim (hypotheses, quantifiers, expected Claim Tier), exact primary file paths (`.tex`/`.md`, blueprint, scripts, witnesses, `.lean`), and declared scope restrictions. Stop and request primaries if any source is missing.

## Fan out

1. Read `~/.agents/model-availability.md` and resolve `refute reviewers` per `math-mode` Harness.
2. Enforce compliance and diversity: every selected slug must be permitted, and the panel must span **at least two distinct model families** (distinct from the proof author's family when known). If unavailable or single-family, report the blocker and point to `/setup-math-mode` rather than silently degrading to single-family review.
3. Spawn one isolated read-only subagent per seat (invisible to each other, first line `Read <path>/worker.md before anything else.` when inside `/math-mode`) with the primary paths and this brief:

> You are an independent adversarial reviewer. Read only the pinned primaries and try to break the claim or proof. Hunt for: (1) a counterexample satisfying all hypotheses (breaking the main claim or an intermediate lemma); (2) exact `file:line` or equation-level logical breakpoints, hidden premises, quantifier swaps, missing boundary/degenerate cases, mismatched external theorem preconditions, or skipped proof obligations; (3) scope mismatches between computational evidence and claim quantifiers. For each finding give: category (`DISPROVED_MAIN` / `DISPROVED_LEMMA` / `UNCLOSED_GAP` / `SCOPE_MISMATCH`), exact location, counterexample or breakpoint derivation, and independent check. Omit style, notation preference, and vague unease. Report "no substantive objections" if none hold.

## Verify

Verify every seat's findings directly before accepting them:
- **Counterexamples**: verify all original hypotheses hold and recompute the violated conclusion in exact arithmetic or step-by-step algebra; drop out-of-scope false counterexamples.
- **Breakpoints**: inspect the cited `file:line` and surrounding context; drop objections already settled by earlier lemmas or definitions, plus all style/prose nits.
- Merge duplicate root causes across seats and log dropped counts with reasons per seat.

## Verdict

- `DISPROVED`: at least one verified counterexample survives (explicitly state whether `DISPROVED_MAIN` or only `DISPROVED_LEMMA`).
- `UNCLOSED`: no counterexample refutes the main claim, but at least one verified gap, hidden premise, or scope mismatch survives.
- `PASSED_ADVERSARIAL_REVIEW`: zero substantive objections survive (Claim Tier max `Audited` once blind statement audit also passes).

If a broken or modified lemma is shared downstream, point immediately to `/lemma-blast-radius`.

**Reply:** pinned scope and primary paths, seats and model families, verdict (explicitly separating `Disproved` vs `Unclosed`), surviving findings with `file:line` and verification output, dropped counts with reasons per seat, and next action.
