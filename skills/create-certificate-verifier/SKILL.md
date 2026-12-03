---
name: create-certificate-verifier
description: "Create a project-local verify-<claim>/ computational certificate verifier that rebuilds objects from raw parameters with dual calibration. Use for /create-certificate-verifier or certifying finite sweeps, combinatorial witnesses, or exact algebraic calculations."
disable-model-invocation: true
---

# Create Certificate Verifier

Generate a project-local verification skill (`<skills>/verify-<claim>/`) for mathematical computational evidence (finite-range/branch-and-bound sweeps, combinatorial counterexamples, exact rational matrix/polynomial certificates, SAT/SMT witnesses) written for a cold-start agent or reviewer. Grounds: `principle-kernel-over-prose`, `principle-scope-matched-evidence`, `principle-falsifiable-verifier`, `principle-tier-the-claim`.

Scope boundary: use this skill for mathematical computational certificates. Use `create-lean-verifier` for Lean 4 theorems, and global `pstack` `create-formal-verification-skill` for software/script control-flow TLA+ checks.

## Non-negotiable standards

1. **Pin four facts**: exact claim with primary `file:line`, input parameter/witness versions, exact verified domain (never extrapolate finite bounds to universal claims), and one `uv run` replay command.
2. **Rebuild independently from raw parameters**: read raw parameters and witness payloads directly, reconstructing exact rational (`fractions.Fraction`), integer, symbolic, rigorous interval, or combinatorial objects without importing the generator's core solver/checker or relying on SHA256 hashes, cached logs, or unrigorous float tolerances (`np.allclose`).
3. **Explicit checks, zero `assert`**: enforce every mathematical condition with explicit `if` checks and non-zero exit codes (Python `-O` strips `assert`); reject empty inputs, missing fields, and swallowed exceptions.
4. **Dual calibration**: pass on the real certificate (exit `0` with coverage summary), and fail non-zero at the **intended mathematical check** on a syntactically valid, mathematically wrong negative case (e.g., perturbed coefficient flipping an inequality or breaking positive-definiteness; missing files or bad JSON do not count).
5. **External computation honesty**: if a claim relies on external tables or supercomputer runs with no locally replayable artifacts, label it `External, unverified locally` with source and assumptions, keep it out of `Certificate` tier, and build no fake local pass.

## Steps

1. **Inspect repository primaries.** Gather target claim, covered domain, raw parameters/witnesses, and generator scripts (for understanding structure only). Choose `<skills>` from existing project skill folders (default `.agents/skills/`). Ask the user only for facts absent from the repo; flag unreplayable external dependencies immediately.
2. **Write the independent replay script and negative calibration entry** under `<skills>/verify-<claim>/scripts/`, runnable via `uv run`. Check every premise and conclusion with explicit `if` guards printing failing object ID, expected condition, and measured exact value. Run negative calibration in a temp directory so real witnesses stay untouched.
3. **Write `<skills>/verify-<claim>/SKILL.md`** with valid YAML frontmatter (`name: verify-<claim>`, accurate `description`), zero placeholders, anchored claim/scope, external-unverified notices (if any), one `uv run` replay command, independent reconstruction and zero-`assert` notes, dual-calibration instructions, and `sync_commit` + covered file list.
4. **Prove end-to-end before handoff.** Follow the generated `SKILL.md` cold:
   - run the positive replay command (including under `python -O` to confirm zero `assert` reliance);
   - run the syntactically valid, mathematically wrong negative calibration and confirm non-zero failure at the target mathematical check;
   - verify temp files are cleaned and real witnesses remain untouched.
   Fix verifier bugs or report real mathematical failures; never weaken checks to pass.

**Reply:** verified claim and scope, replay command, independent reconstruction method, positive (`-O`) and negative calibration outputs, `sync_commit`, any `External, unverified locally` notices, and pointer to `/maintain-certificate-verifier`.
