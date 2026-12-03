---
name: maintain-certificate-verifier
description: "Maintain a project-local verify-<claim>/ computational verifier after claims, parameters, or scripts change, separating verifier drift from claim failure. Use for /maintain-certificate-verifier or re-syncing computational certificates."
disable-model-invocation: true
---

# Maintain Certificate Verifier

Keep a project-local `verify-<claim>/` skill aligned after claims, parameters, witness schemas, or generator scripts evolve, and separate verifier drift from true mathematical failure. Grounds: `principle-falsifiable-verifier`, `principle-scope-matched-evidence`, `principle-kernel-over-prose`, `principle-tier-the-claim`.

## Outcomes

Report exactly one outcome:
- **`in-sync`**: no change since `sync_commit` affects the check, and positive + negative calibration pass.
- **`updated`**: interface drift or documented claim evolution updated the verifier, dual calibration passes, and `sync_commit` advanced.
- **`claim-failed`**: the verifier faithfully encodes the current claim and parameters, and replay shows the mathematical claim or witness fails (real math defect, not drift; hold `sync_commit`).
- **`blocked`**: missing local artifacts, broken environment, or contradictory manuscript claims prevent alignment (hold `sync_commit`).

If an update fixes drift and then exposes a broken claim, report **`claim-failed`** and hold `sync_commit`.

## Edit scope

Edit only `<skills>/verify-<claim>/` (its `SKILL.md`, replay scripts, and calibration tests). Leave manuscripts, generators, and witness data untouched unless explicitly instructed. Keep all mathematical bounds exact, zero-`assert`, and generator-independent.

## Steps

1. **Locate target verifier and baseline.** Find `verify-<claim>/` in `.agents/skills/`, `.cursor/skills/`, `.claude/skills/`, or `.pi/skills/` (ask if multiple; point to `/create-certificate-verifier` if absent). Read its anchored claim, scope, covered files, replay command, and `sync_commit` (defaulting to the verifier's last git commit if unrecorded, and note it).
2. **Run as-is first.** Record the baseline exit code and output before editing. A pass only proves the old check passes on the old interface; defer attributing failures until step 5.
3. **Audit every change since `sync_commit`** (through working tree) across manuscript claims, parameters, witnesses, and generators. Classify each change:
   - no mathematical effect (comments/formatting);
   - verifier drift (format/field/path change, same math);
   - documented claim or scope evolution (cite exact commit and `file:line`, old vs new);
   - unexplained weakening or suspected claim failure;
   - lost local artifacts (downgrade to `External, unverified locally`, never fake a pass).
4. **Update from primaries, not to force green.** Re-align reconstruction, `SKILL.md` claim/scope tables, and negative calibration targets from current primaries while preserving exact arithmetic and zero `assert`.
5. **Dual-calibrate and decide.**
   - Run positive replay (including `python -O`). If a faithful verifier fails on the real witness, classify `claim-failed` with failing object ID, expected condition, and measured value, and recommend `/lemma-blast-radius`.
   - After positive passes, run the syntactically valid, mathematically wrong negative case and confirm failure at the exact math check, then clean temp artifacts.
6. **Cold-verify before advancing `sync_commit` (only on `in-sync` or `updated`).** Update covered files and `SKILL.md` (holding `sync_commit`), run the updated `SKILL.md` replay command cold, and advance `sync_commit` only after both dual calibration (step 5) and cold replay pass.

**Reply:** outcome (`Verifier drift` vs `Claim failure` stated plainly), commit range audited, verifier edits with reasons, positive (`-O`) and negative calibration outputs, `sync_commit` status, and any `External, unverified locally` or `lemma-blast-radius` follow-up.
