---
name: principle-primary-source-only
description: Audit and cite only pinned primary manuscripts, scripts, Lean files, and original papers, never summaries or reconstructions.
disable-model-invocation: true
---

# Primary Source Only

Ground every audit verdict, proof endorsement, and external theorem citation in a pinned primary artifact. Summaries, chat recalls, and agent reconstructions quietly drop edge hypotheses.

- **Pin the snapshot**: bind each verdict to exact file paths, line ranges, theorem names, or a Git commit SHA.
- **Read full primaries**: inspect definitions, axioms, and full proof bodies directly rather than author summaries or truncated excerpts.
- **Check external theorem preconditions at the source**: verify exact theorem numbers and hypotheses in the original paper or library before invoking them.
- **Invalidate stale sign-offs**: re-audit or downgrade whenever the primary file changes after review.
