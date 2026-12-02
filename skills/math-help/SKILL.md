---
name: math-help
description: Guides users through no-more-math setup, /math-mode, and choosing the right math skill, playbook, or principle.
disable-model-invocation: true
---

# Math Help

Answer questions about `no-more-math` setup, routing, and troubleshooting, and hand the user one ready-to-paste prompt. Do not start research work on a help question.

If the message asks to run real work ("use math-mode to prove this lemma"), check whether `math-mode` is installed: run under `math-mode` if present, otherwise explain installation is required first. Verify skill names against installed skills before quoting them; state clearly when a global `pstack` skill is not installed.

## 1. Identify the need

Jump straight to the relevant section when clear. Otherwise ask one multiple-choice question:
- Set up math models and budget (`setup-math-mode`)
- Start a task with `/math-mode`
- Pick a skill, playbook, or principle
- Fix a drifting, costly, or overstated run
- Clarify the boundary with global `pstack`

Mention environment state only when it changes the answer:
- Missing math model settings (per `math-mode` Harness) -> suggest `/setup-math-mode` (honoring `~/.agents/model-availability.md`).
- Project lacks a computational `verify-*` skill when asking about numerical/combinatorial certificates -> suggest `/create-certificate-verifier`.
- Project has Lean 4 (`lakefile.*`) without `verify-lean-*` when asking about formal verification -> suggest `/create-lean-verifier`.

## 2. Setup and cost control

1. Install all 22 skills (11 functional + 11 principles) via absolute symlinks from `no-more-math` using `scripts/install_symlinks.py`.
2. Run `/setup-math-mode` to configure the 7 math roles separately from software-engineering `pstack-models.md`.
3. Start every non-trivial math task with `/math-mode`, stating the target proposition, constraints, and desired Claim Tier.

**Cost levers:** `research-loop` and `refute` spend the most tokens. To reduce cost, rerun `/setup-math-mode` with a smaller budget, trim `refute reviewers` (keeping at least 2 distinct families), or set lightweight roles to `inherit-parent` / `auto`.

## 3. Companion skills (11)

Default to `/math-mode`; invoke a companion directly for a standalone gate or action:

| Need | Skill |
|---|---|
| Daily research entry routing 17 playbooks and principles | `math-mode` |
| Setup, routing advice, and one-shot prompt recipes | `math-help` |
| Configure 7 math role models and reasoning budget | `setup-math-mode` |
| Factor a complex theorem into a Tao-style Blueprint DAG | `blueprint` |
| Cheap counterexample sweep before long proofs | `falsify-first` |
| Cross-family adversarial review on pinned primaries | `refute` |
| Trace downstream impact and Minimal Rollback after lemma edits | `lemma-blast-radius` |
| Create or sync a project-local computational `verify-*` skill | `create-certificate-verifier`, `maintain-certificate-verifier` |
| Create or sync a project-local Lean 4 `verify-lean-*` skill | `create-lean-verifier`, `maintain-lean-verifier` |

**Close calls:**
- `blueprint` decomposes the theorem into a DAG; `falsify-first` probes a concrete conjecture or bottleneck lemma for counterexamples.
- `refute` reads the full proof across families for counterexamples and logic breakpoints; `statement-auditor` is a blind, proof-isolated check for 1:1 statement equivalence.
- `create-certificate-verifier` checks exact computational witnesses; `create-lean-verifier` checks Lean 4 theorems; global `pstack` `create-formal-verification-skill` handles software/script control-flow TLA+ checks.

## 4. Playbooks, principles, and global `pstack`

- **17 playbooks** (routed inside `/math-mode`, no slash commands): Scope/Explore (`scope`, `literature-hunt`, `blueprint`, `explore`, `research-loop`, `explain`), Prove/Optimize (`prove`, `disprove`, `bound-hillclimb`, `tighten-proof`), Verify/Formalize (`audit-proof`, `formalize`), Lifecycle (`resume`, `pause-safely`, `autonomous-run`, `package-result`, `author-math-skill`).
- **11 math principles** (`principle-*`, `disable-model-invocation: true`): steer by name when an agent drifts (see `math-mode` Principles).
- **Not shipped here (global `pstack`)**: 22 functional skills (`swarm`, `arena`, `figure-it-out`, `show-me-your-work`, `recall`, `ketchup`, `ketchup-video`, `in-your-own-words`, `sharpen`, `reframe`, `how`, `why`, `teach`, `unslop`, `bro`, `technical-writing`, `reflect`, `correct`, `benchmark-checklist`, `create-formal-verification-skill`, `maintain-formal-verification-skill`, `statechart`) and 8 general principles (`principle-attack-the-premise`, `principle-build-the-lever`, `principle-encode-lessons-in-structure`, `principle-exhaust-the-design-space`, `principle-guard-the-context-window`, `principle-never-block-on-the-human`, `principle-sequence-verifiable-units`, `principle-subtract-before-you-add`).

## 5. Prompt recipes and troubleshooting

Adapt at most **one** recipe per reply:
- Scope + literature + blueprint: `/math-mode Run scope and literature-hunt on <problem>, then build a Tao-style blueprint DAG before proving.`
- Multi-branch evolution: `/math-mode Start research-loop on <problem> with 3 distinct branches, falsify-first, fast exact probes, council pruning into Dead-End Ledger, and a ketchup checkpoint.`
- Adversarial audit: `/refute Audit <path:theorem> from primary sources only; report verified counterexamples or exact breakpoints, splitting Disproved vs Unclosed.`
- Minimal rollback: `/lemma-blast-radius <Lemma X> changed from <old> to <new> in <path>; trace real dependents and give the Minimal Rollback.`
- Project verifiers: `/create-certificate-verifier` for `<witness path>` or `/create-lean-verifier` for `<Namespace.Theorem>` against `<manuscript path>`.

| Symptom | Fix |
|---|---|
| Long proof started without checking truth | Stop, invoke `principle-falsify-before-proving`, run `/falsify-first` |
| Gaps hidden behind "obviously" / "similarly" | Invoke `principle-explicit-obligations` to list every open gap |
| Lean compiles cleanly with weakened premises | Run blind `statement-auditor` per `principle-statement-fidelity` |
| Numerical checks presented as a general proof | Apply `principle-tier-the-claim` and `principle-scope-matched-evidence` |
| Agent rewrites whole draft after one broken lemma | Stop and run `/lemma-blast-radius` per `principle-minimal-rollback` |
| Edited `math-models.md` not taking effect | Start a new session in Cursor/Claude Code; verify path and syntax elsewhere |

**Reply:** lead with the direct answer, include at most one tailored prompt block, and keep it concise unless asked for the full catalog.
