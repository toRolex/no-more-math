# no-more-math

我是 ROLEX，做数学研究时会让 agent 找反例、拆引理、查证明。最麻烦的是它写完了一页推导，我却得从头查：哪一步证过，哪一步只是试了几个数？

`no-more-math` 是我为这些任务整理的一组技能。给它原题和稿件，它可以帮你找出第一处缺口。让另一个模型来审，或者让 Lean 来验，检查的仍然得是同一道题。

## 安装

```bash
npx skills add toRolex/no-more-math
```

选择全部 22 个技能和你使用的客户端。

## 上手

1. 用 [`/setup-math-mode`](./skills/setup-math-mode/SKILL.md) 选模型和预算。
2. 选 [`/math-mode`](./skills/math-mode/SKILL.md)，给它一道题或一份稿件。在 Codex 里选 `$math-mode`。

不知道怎么开口？问 [`/math-help`](./skills/math-help/SKILL.md)，或者看[使用指南](./docs/guide/README.md)。

## 用法

### 只用 `/math-mode`

```text
/math-mode 我把引理 2.1 的条件从半正定改成了正定。读一下稿件 v3，告诉我后面哪些定理需要重证。先别改稿。
```

```text
/math-mode 这段 Lean 证明已经编过了。把定理签名和原题逐条对照，看看有没有多加假设或漏掉边界情形。
```

不需要在提示词里写流程名。`math-mode` 会选一个 playbook，按步骤读取用到的技能和原则。项目里已暂停的工作不会因为你选了它就恢复。

## 操作流程

<details>
<summary>查看 17 个流程</summary>

| 名称 | 何时用 |
|---|---|
| [`scope`](./skills/math-mode/playbooks/scope.md) | 写清命题的对象、量词和假设。 |
| [`literature-hunt`](./skills/math-mode/playbooks/literature-hunt.md) | 找原论文，逐条核对定理的适用条件。 |
| [`blueprint`](./skills/math-mode/playbooks/blueprint.md) | 画出引理之间的依赖，找出最先要证的一条。 |
| [`explore`](./skills/math-mode/playbooks/explore.md) | 用小算例比较两种解释。 |
| [`research-loop`](./skills/math-mode/playbooks/research-loop.md) | 并行尝试几条路线，记录淘汰原因，再决定哪条值得继续。 |
| [`explain`](./skills/math-mode/playbooks/explain.md) | 解释已有推导，不另起证明。 |
| [`prove`](./skills/math-mode/playbooks/prove.md) | 写出证明；若证不完，指出第一个缺口。 |
| [`disprove`](./skills/math-mode/playbooks/disprove.md) | 给出反例，分别验算题设和结论。 |
| [`bound-hillclimb`](./skills/math-mode/playbooks/bound-hillclimb.md) | 在相同条件下比较新旧界。 |
| [`tighten-proof`](./skills/math-mode/playbooks/tighten-proof.md) | 删去不必要的假设和推导。 |
| [`audit-proof`](./skills/math-mode/playbooks/audit-proof.md) | 审查固定版本的证明和证书。 |
| [`formalize`](./skills/math-mode/playbooks/formalize.md) | 用 Lean 形式化，并把定理签名与原题逐项比对。 |
| [`resume`](./skills/math-mode/playbooks/resume.md) | 从上次记录的缺口继续。 |
| [`pause-safely`](./skills/math-mode/playbooks/pause-safely.md) | 记下已证引理、失败路线和下一步。 |
| [`autonomous-run`](./skills/math-mode/playbooks/autonomous-run.md) | 在指定预算内继续研究，保留决策记录。 |
| [`package-result`](./skills/math-mode/playbooks/package-result.md) | 整理结论、适用范围和复现命令。 |
| [`author-math-skill`](./skills/math-mode/playbooks/author-math-skill.md) | 修改数学技能并验证分发包。 |

</details>

## 功能技能

<details>
<summary>查看 11 个技能</summary>

| 名称 | 何时用 |
|---|---|
| [`/math-mode`](./skills/math-mode/SKILL.md) | 选择当前任务的流程。 |
| [`/math-help`](./skills/math-help/SKILL.md) | 帮你选流程，给出可直接用的提示词。 |
| [`/setup-math-mode`](./skills/setup-math-mode/SKILL.md) | 给数学工种分配模型和预算。 |
| [`/blueprint`](./skills/blueprint/SKILL.md) | 把定理拆成引理，写出每条引理的输入与结论。 |
| [`/falsify-first`](./skills/falsify-first/SKILL.md) | 在小规模和边界情形中找反例。 |
| [`/refute`](./skills/refute/SKILL.md) | 让不同模型独立审稿，留下能定位的异议。 |
| [`/lemma-blast-radius`](./skills/lemma-blast-radius/SKILL.md) | 查出哪些下游结论依赖刚改过的引理。 |
| [`/create-certificate-verifier`](./skills/create-certificate-verifier/SKILL.md) | 为项目建立可重放的计算证书检查。 |
| [`/maintain-certificate-verifier`](./skills/maintain-certificate-verifier/SKILL.md) | 证书或脚本变动后，区分检查器过时和结论失效。 |
| [`/create-lean-verifier`](./skills/create-lean-verifier/SKILL.md) | 为项目建立 Lean 构建、公理检查和题面盲审。 |
| [`/maintain-lean-verifier`](./skills/maintain-lean-verifier/SKILL.md) | 定义或论文变更后，确认 Lean 仍在证明原题。 |

</details>

## 子代理

主会话选择流程。[`math-agent`](./agents/math-agent.md) 可以推导引理、写验算脚本或 Lean 证明；[`statement-auditor`](./agents/statement-auditor.md) 单独核对原题与最终陈述。安装技能不会自动注册具名子代理。支持委派的客户端可以把随包提示词交给普通子代理。

## 数学原则

<details>
<summary>查看 11 条原则</summary>

| 名称 | 何时用 |
|---|---|
| [`principle-statement-fidelity`](./skills/principle-statement-fidelity/SKILL.md) | 逐项核对对象、量词和假设。加了前提，就写成条件结论。 |
| [`principle-falsify-before-proving`](./skills/principle-falsify-before-proving/SKILL.md) | 做长证明前，先试小例和退化情形。 |
| [`principle-kernel-over-prose`](./skills/principle-kernel-over-prose/SKILL.md) | 优先用精确算术、区间算术或内核检查核实结果。 |
| [`principle-blueprint-before-tactics`](./skills/principle-blueprint-before-tactics/SKILL.md) | 先写清引理接口，再做长推导。 |
| [`principle-explicit-obligations`](./skills/principle-explicit-obligations/SKILL.md) | 指出具体缺哪一步，不按“显然”等词判错。 |
| [`principle-primary-source-only`](./skills/principle-primary-source-only/SKILL.md) | 审原稿、原式与源码，不拿摘要替代。 |
| [`principle-scope-matched-evidence`](./skills/principle-scope-matched-evidence/SKILL.md) | 只对实际检查过的范围下结论。 |
| [`principle-falsifiable-verifier`](./skills/principle-falsifiable-verifier/SKILL.md) | 让正确样本通过，也让格式合法的错误样本失败。 |
| [`principle-minimal-rollback`](./skills/principle-minimal-rollback/SKILL.md) | 只撤回依赖失效引理的结论。 |
| [`principle-tier-the-claim`](./skills/principle-tier-the-claim/SKILL.md) | 按证据给结论分级，另行报告文献新颖性。 |
| [`principle-teachable-proof`](./skills/principle-teachable-proof/SKILL.md) | 让另一位研究者能看懂并复核关键步骤。 |

</details>

## 结果怎么读

“这一步没证出来”和“这个命题是错的”是两种结果。前者要指出断在哪一步；后者要给出满足全部假设的反例。

证据分六档：`Conjecture`、`Numerical`、`Candidate`、`Audited`、`Certificate`、`Lean Kernel`。没有本地重放的计算标为 `External, unverified locally`。局部引理通过 Lean 检查，不算证明整道题。文献新颖性另算，未核对时写 `novelty: UNKNOWN`。

## 不随本仓分发

- 多路并行与编排：`swarm`、`arena`、`figure-it-out`。
- 记忆、简报与决策轨迹：`show-me-your-work`、`recall`、`ketchup`、`ketchup-video`。
- 问题澄清与术语对齐：`in-your-own-words`、`sharpen`、`reframe`。
- 理解与教学：`how`、`why`、`teach`。
- 写作、去套话与复盘：`unslop`、`bro`、`technical-writing`、`reflect`、`correct`。
- 基准与软件控制流形式化：`benchmark-checklist`、`create-formal-verification-skill`、`maintain-formal-verification-skill`、`statechart`。

复用的原则：`principle-attack-the-premise`、`principle-build-the-lever`、`principle-encode-lessons-in-structure`、`principle-exhaust-the-design-space`、`principle-guard-the-context-window`、`principle-never-block-on-the-human`、`principle-sequence-verifiable-units`、`principle-subtract-before-you-add`。

需要某项外部技能但没安装时，报告缺少哪项以及哪一步做不了。Lean 4、Lake、Mathlib、Python 数学库和用户模型配置另行准备。软件控制流的 TLA+ 检查仍用 pstack，数学定理用本仓 Lean 验证器。

## 按自己的项目调整

[`setup-math-mode`](./skills/setup-math-mode/SKILL.md) 管数学工种的模型分配。在 Codex 和 Claude Code 中，只有它允许隐式调用。其他客户端是否自动选用技能，取决于客户端。你可以只选入口，也可以直接点名某个技能。

[研究案例](./docs/guide/collaboration-traces.md) · [术语](./GLOSSARY.md) · [设计来源与致谢](./NOTICE.md)
