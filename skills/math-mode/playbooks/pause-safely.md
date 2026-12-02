### Pause Safely

**Stop at a clean atomic boundary on pause requests, budget limits, or human gates, leaving a cold-start checkpoint. Skip if the user ordered an uninterrupted run.**

1. Finish the current atomic check or revert half-finished edits cleanly; launch no new branches and cancel idle child agents so no background writes race the workspace.
2. Take zero irreversible actions: no unrequested PRs, no force-pushes, no deletion of data or drafts, no edits to problem statements.
3. Persist state to disk (project notes or `/tmp/<slug>-math-resume.md`, referencing existing `show-me-your-work` paths instead of duplicating them):
   - pinned verbatim statement version and target Claim Tier;
   - per-lemma/branch Claim Tiers (verified vs unverified separated);
   - exact **first unproved step** (lemma ID, equation, or `file:line`);
   - Dead-End Ledger additions;
   - exact replay commands (`uv run` / `lake build`), inputs, and exit codes;
   - working-tree cleanliness, uncommitted paths, and first concrete action for [resume.md](resume.md).
4. If stopped at a human gate, state in one sentence what decision is missing and which route each option triggers.

**Reply:** where work stopped, checkpoint and log paths, working-tree status, highest verified Claim Tier, first unproved step, Dead-End Ledger delta, and first [resume.md](resume.md) command.
