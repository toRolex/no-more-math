---
name: lemma-blast-radius
description: "Minimal Rollback and downstream dependency tracing after a shared lemma, premise, notation, or certificate interface changes. Use for /lemma-blast-radius or auditing what a lemma edit or refutation breaks."
disable-model-invocation: true
---

# Lemma Blast Radius

Trace what a changed, weakened, or refuted shared lemma, hypothesis, constant, or certificate interface breaks downstream across manuscripts, scripts, certificates, and Lean files, then define the Minimal Rollback boundary. Audit and plan only; make no bulk edits without authorization. Grounds: `principle-minimal-rollback`, `principle-primary-source-only`, `principle-explicit-obligations`, `principle-tier-the-claim`.

Listing grep hits is not the job: grep misses implicit constant/schema coupling and flags harmless background mentions. Trace real logical dependency edges and preserve old versions with structured errata rather than silently overwriting history.

## Verification ladder for "cleared" claims

Push each key safety fact as far down this ladder as is cheap, and state where it stopped:
1. Assertion only (never sufficient).
2. Exact primary `file:line` reference.
3. Step-by-step check that call sites satisfy the tightened premise or have an independent proof path.
4. Executed check (`uv run` certificate replay or `lake build`) confirming zero breakage.

## Steps

1. **Characterize the change.** Read before/after primaries and state the logical direction: tightened premise, weakened conclusion, or changed notation/constant/schema meaning. Extract **the one safety fact** that clears most downstream dependents if true (e.g., "new premise requires `n >= 3` while Section 4 assumes `n >= 5`").
2. **Trace five dependency edge classes:**
   - explicit references (`\ref{}`, `Lemma X`, Lean identifiers);
   - transitive Blueprint DAG or Lean import chains (record hop count);
   - implicit notation, constant bounds, normalizations, or thresholds used without citing the lemma ID;
   - certificate generators and `verify-*` replay scripts sharing data schemas;
   - corresponding Lean signatures, abstracts, and introductions restating the result.
3. **Classify every candidate downstream node** from its full primary context:
   - `IMPACTED_BROKEN`: fails new premise or needs lost conclusion strength; downgrade Claim Tier (old -> new) and add to Minimal Rollback.
   - `IMPACTED_NEEDS_RECHECK`: likely still holds, but needs a bridge step, `verify-*` replay, or `lake build` rerun.
   - `UNAFFECTED_CLEARED`: background mention only, independent proof path, or call site naturally satisfies the new premise (cite `file:line` or run output).
4. **Lock Minimal Rollback and preserve errata.** Name the exact nodes to roll back vs preserve intact, record the archived version/commit and a structured errata / Dead-End Ledger entry, and give the topological re-verification order.

**Reply:** change summary and logical direction, the one safety fact (with ladder level and proof), `IMPACTED_BROKEN` table (node, `file:line`, hops, break reason, tier downgrade), `IMPACTED_NEEDS_RECHECK` with cheapest checks, `UNAFFECTED_CLEARED` with evidence, errata draft, and topological Minimal Rollback plan.
