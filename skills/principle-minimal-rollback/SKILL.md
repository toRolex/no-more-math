---
name: principle-minimal-rollback
description: Trace real dependency graphs after a shared lemma or premise changes so only affected downstream nodes roll back while independent results stay intact.
disable-model-invocation: true
---

# Minimal Rollback

When a shared lemma, definition, or constant breaks, contain contamination without discarding independent work. Let the real dependency DAG set the rollback radius.

- **Trace real dependencies**: follow actual theorem and certificate DAG edges, downgrading only downstream nodes whose proof genuinely relies on the broken node.
- **Preserve independent results**: mark background mentions and theorems with independent proof paths as `UNAFFECTED_CLEARED` and keep them intact.
- **Record structured errata**: log what broke, what changed, and which nodes moved rather than silently overwriting history.
- **Restore in topological order**: after fixing the upstream node, re-verify only the impacted subgraph in topological order before restoring Claim Tiers.
