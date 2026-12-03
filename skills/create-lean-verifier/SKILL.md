---
name: create-lean-verifier
description: "Create a project-local verify-lean-<target>/ Lean 4 verifier enforcing zero-sorry lake build, #print axioms whitelist, decide/native_decide audit, and blind statement review. Use for /create-lean-verifier or setting up Lean 4 theorem acceptance gates."
disable-model-invocation: true
---

# Create Lean Verifier

Generate a project-local Lean 4 acceptance skill (`<skills>/verify-lean-<target>/`) for a cold-start agent enforcing kernel build integrity, axiom hygiene, trust-boundary transparency, and 1:1 statement equivalence. Grounds: `principle-kernel-over-prose`, `principle-statement-fidelity`, `principle-falsifiable-verifier`, `principle-tier-the-claim`.

Scope boundary: use this skill for Lean 4 theorem formalizations. Use `create-certificate-verifier` for computational certificates, and global `pstack` `create-formal-verification-skill` for software/script control-flow TLA+ checks.

## Six mandatory gates

1. **Pinned metadata**: lock `lean-toolchain`, Git commit, `lakefile.lean`/`lakefile.toml`, target module, manuscript source paths, and fully qualified Lean theorem names (`Namespace.TheoremName`).
2. **Full zero-`sorry` build**: full `lake build` across target modules and transitive dependencies exits `0` with zero `sorry`, `admit`, or `sorryAx`.
3. **`#print axioms` whitelist**: check every target theorem against `[propext, Classical.choice, Quot.sound]` (or empty); reject `sorryAx`, custom `axiom`, or unapproved axioms.
4. **`decide` vs `native_decide` trust boundary**: inspect `#print axioms` and source for `native_decide`, `Lean.ofReduceBool`, and `Lean.trustCompiler`. Per `principle-tier-the-claim`, any `native_decide` / `Lean.ofReduceBool` disqualifies pure `Lean Kernel`; report approved exceptions separately as `Extended trust boundary (native_decide)`.
5. **Blind statement audit**: invoke bundled [statement-auditor](references/statement-auditor.md) in **Mode 2** in an isolated read-only subagent, passing only its allowed contract inputs (verbatim prose statement, final Lean signature + transitive custom definitions, `lake build`, `#print axioms`, and `decide`/`native_decide` summary; zero proof tactics or rationale).
6. **Sync record**: record covered manuscript paths, Lean files, and passing `sync_commit` in the generated `SKILL.md`.

## Steps

1. **Inspect Lean project and manuscript primaries.** Read `lean-toolchain`, `lakefile.*`, `git rev-parse HEAD`, fully qualified theorem names, and matching manuscript clauses. Select `<skills>` (default `.agents/skills/`). If `lake build` already fails, report the real build state instead of faking a green skill.
2. **Build a read-only verification script** under `<skills>/verify-lean-<target>/scripts/` (non-invasive to main Lean sources) that runs full `lake build`, executes `#print axioms <FullTheoremName>` via `lake env lean` or a temp driver, enforces the axiom whitelist, scans `native_decide` / `Lean.ofReduceBool` / `Lean.trustCompiler`, and fails non-zero via explicit `if` checks (zero `assert`).
3. **Write `<skills>/verify-lean-<target>/SKILL.md`** with valid YAML frontmatter (`name: verify-lean-<target>`, accurate `description`), zero placeholders, pinned metadata and `sync_commit`, axiom and `native_decide` policy, single-command kernel gate, Mode 2 blind-audit procedure, and negative-calibration steps.
4. **Run end-to-end positive and negative checks before handoff.**
   - **Positive**: execute the generated `SKILL.md` cold, including `lake build`, `#print axioms`, `native_decide` scan, and a live Mode 2 [statement-auditor](references/statement-auditor.md) run.
   - **Negative**: inject a `sorry`, custom `axiom`, or unapproved `native_decide` in a temp copy or scratch check driver, verify the script fails non-zero, then clean up completely and confirm a clean working tree.
   Report real build, axiom, or statement-drift failures honestly without weakening signatures or whitelists.

**Reply:** locked theorem names and toolchain, `lake build` and `#print axioms` outputs, `decide`/`native_decide` audit, Mode 2 blind-audit verdict, negative-calibration result, `sync_commit`, and pointer to `/maintain-lean-verifier`.
