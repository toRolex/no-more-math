# no-more-math

我是 ROLEX。我用 agent 找反例、拆引理，也拿它审稿和写 Lean。

最耗时间的不是让它写推导，而是它几分钟写完一页看起来很顺的证明，我还得逐行确认它到底证了什么，哪儿只代了几个数，哪儿偷偷加了假设。

我把这套做法收进了 `math-mode`。先试小例，再写证明，交稿时注明哪一步没证，哪些结果有验算。

遇到难题可以分几路同时试。跑不通的路线带着具体反例记进失败记录，后面的分支不用重复走同一条死路。

写证明和审证明可以用不同模型。对抗审稿至少用两个模型家族。

## 安装

```bash
npx skills add toRolex/no-more-math
```

安装时选全部 22 个技能和你用的客户端。Claude Code 和 Cursor 用 `/` 选技能（`/math-mode`），Codex 用 `$`（`$math-mode`）。

## 上手

两步：

1. 运行 [`/setup-math-mode`](./skills/setup-math-mode/SKILL.md)（可选），选好推理预算和各角色模型。
2. 遇到需要严谨推导、反例检验或形式化的数学任务时，调用 [`/math-mode`](./skills/math-mode/SKILL.md)。

第一次用可以看[使用指南](./docs/guide/README.md)。拿不准该选哪个技能时，问 [`/math-help`](./skills/math-help/SKILL.md)。

就这些。其他技能按场景调用，`math-mode` 会在走到对应步骤时自动读取它们。

## 用法

[`/math-mode`](./skills/math-mode/SKILL.md) 里面有 17 套 playbook。日常直接发任务就行，不需要在提示词里点名流程。

```text
/math-mode 我把 draft-v2.md 里引理 2.1 的条件从半正定改成了正定，改动在 draft-v3.md。对比两版，列出后面哪些定理需要重证、哪些只需复查、哪些不受影响，先别改稿。
```

```text
/math-mode 这段 Lean 证明已经编过了。对照原题逐条核对定理签名，看看有没有多加假设或漏掉边界情形。
```

<details>
<summary>全部 17 套 playbook</summary>

| playbook | 什么时候用 |
|---|---|
| [scope](./skills/math-mode/playbooks/scope.md) | 核对命题的对象、定义域、量词和隐含假设。 |
| [literature-hunt](./skills/math-mode/playbooks/literature-hunt.md) | 查中英俄等语种的原论文，核对已有定理用在哪些条件下。 |
| [blueprint](./skills/math-mode/playbooks/blueprint.md) | 列出引理之间的依赖和最难的一步。 |
| [explore](./skills/math-mode/playbooks/explore.md) | 先算几个小例和对照实验，看猜想是否有反例。 |
| [research-loop](./skills/math-mode/playbooks/research-loop.md) | 分几路试，记下每条路线为什么放弃，再决定往哪走。 |
| [explain](./skills/math-mode/playbooks/explain.md) | 引用原文解释已有定理、推导或审稿记录，不改稿。 |
| [prove](./skills/math-mode/playbooks/prove.md) | 写证明；长证明先拆引理，没证完就指出第一处缺口。 |
| [disprove](./skills/math-mode/playbooks/disprove.md) | 构造反例，用精确算术分别验算反例满足假设、不满足结论。 |
| [bound-hillclimb](./skills/math-mode/playbooks/bound-hillclimb.md) | 在相同条件下比较新旧界，每次改进留复现脚本。 |
| [tighten-proof](./skills/math-mode/playbooks/tighten-proof.md) | 简化原证明；若能去掉定理假设，另标为加强版并复查。 |
| [audit-proof](./skills/math-mode/playbooks/audit-proof.md) | 审固定版本的现有证明、陈述和计算证书。 |
| [formalize](./skills/math-mode/playbooks/formalize.md) | 写 Lean 4 证明，写 tactic 前后都核对题面，最后查构建与公理白名单。 |
| [resume](./skills/math-mode/playbooks/resume.md) | 从上次的缺口接着做，或把新意见接到对应步骤。 |
| [pause-safely](./skills/math-mode/playbooks/pause-safely.md) | 记下已证引理、失败路线和下一步，方便之后接手。 |
| [autonomous-run](./skills/math-mode/playbooks/autonomous-run.md) | 在授权和预算内继续，记下关键决定。 |
| [package-result](./skills/math-mode/playbooks/package-result.md) | 整理结论、适用范围、证据档位和复现命令。 |
| [author-math-skill](./skills/math-mode/playbooks/author-math-skill.md) | 改数学技能并检查分发包。 |

</details>

调用 `math-mode` 后，它会按任务选一套 [playbook](./skills/math-mode/playbooks/)：

1. 把步骤按顺序放进待办列表。
2. 走到对应步骤时，自动读取需要的技能和原则。
3. 给每条结论标明证据档位（`Conjecture`、`Numerical`、`Candidate`、`Audited`、`Certificate`、`Lean Kernel`），把“找到反例证伪了”和“这一步还没证完”分开写清。

完整规则和路由表在 [`skills/math-mode/SKILL.md`](./skills/math-mode/SKILL.md)。

## 技能

想单独做某一步，可以直接调用下面的技能：

```text
/falsify-first 这个不等式在 n=2、n=3 以及矩阵奇异时还成立吗？先写精确算术脚本测一下。
```

```text
/refute 审一下 draft-v3.md 里的定理 4.2，只看原稿，给我可复核的反例或第一处逻辑断点。
```

<details>
<summary>全部 11 个技能</summary>

| 技能 | 什么时候直接用 |
|---|---|
| [`/math-mode`](./skills/math-mode/SKILL.md) | 选流程并按步骤执行，默认入口。 |
| [`/math-help`](./skills/math-help/SKILL.md) | 拿不准该选哪个技能或 playbook 时，只给提示词，不执行任务。 |
| [`/setup-math-mode`](./skills/setup-math-mode/SKILL.md) | 配推理预算和 7 个数学角色的模型。 |
| [`/blueprint`](./skills/blueprint/SKILL.md) | 写长算式或 Lean tactic 之前，先把定理拆成引理依赖图并列清接口。 |
| [`/falsify-first`](./skills/falsify-first/SKILL.md) | 投入长证明前，先用小例和边界找反例，失败路线写进失败记录。 |
| [`/refute`](./skills/refute/SKILL.md) | 拉不同模型家族审固定版本的证明草稿，找具体反例或第一处逻辑断点，区分 `Disproved` 和 `Unclosed`。 |
| [`/lemma-blast-radius`](./skills/lemma-blast-radius/SKILL.md) | 共享引理改动或失效后，查出哪些下游结论需要重证。 |
| [`/create-certificate-verifier`](./skills/create-certificate-verifier/SKILL.md) | 给项目加 `verify-<claim>/` 技能，从原始参数重算证书，校验器必须拒绝数学上错误的输入。 |
| [`/maintain-certificate-verifier`](./skills/maintain-certificate-verifier/SKILL.md) | 证书或脚本变了，查是检查器旧了还是结论错了。 |
| [`/create-lean-verifier`](./skills/create-lean-verifier/SKILL.md) | 给项目加 `verify-lean-<target>/` 技能，确认完整构建通过、没有 `sorry`，再查公理依赖、`decide`/`native_decide` 和题面。 |
| [`/maintain-lean-verifier`](./skills/maintain-lean-verifier/SKILL.md) | 定义或稿子变了，复查 Lean 定理是否仍与原题等价。 |

</details>

<details>
<summary>更多场景的提示词示例</summary>

```text
核对题面:   /math-mode 先只核对 problems/01.md 的对象、量词和隐含假设，别开始证明。
查文献:     /math-mode 查中英俄文献里关于这个紧算子谱隙估计的已知定理，逐条核对原论文前提。
引理依赖:   /math-mode 画出主定理的引理依赖，指出最先该检查哪一步。
小例探索:   /math-mode 先在小维度和退化网格上算几组精确算例，看看这个不等式有没有反例。
多路尝试:   /math-mode 对命题 05 试三个方向，最多 90 分钟。每轮告诉我排除了什么、下一步值得试什么。
解释推导:   /math-mode 只解释 ROUTE.md 第 2 节的假设 S 和主定理的关系，引用原文行号，不改稿。
写证明:     /math-mode 尝试证明引理 3.2。证不完就停在第一处缺口，写清还缺什么。
找反例:     /math-mode 怀疑猜想 1.4 在边界处不成立，找一个最小反例并用精确有理数验算。
压常数:     /math-mode 固定当前基线和条件，把误差界里的常数继续往下压，每次改进留复现脚本。
缩短证明:   /math-mode 缩短第 3 节的证明，不改结论。
整稿审校:   /math-mode 对稿件 v3 做独立审查：跑跨家族 refute、陈述盲审，再重算计算证书。
形式化:     /math-mode 把引理 2.4 写进 formal/ 目录，写证明前先核对签名，最后查构建和公理白名单。
暂停交接:   /math-mode 先停在这里，记下已证引理、失败路线和下一步。
整理交付:   /math-mode 整理当前结果，标清每条结论的依据、复现命令和没覆盖的范围。
反例先行:   /falsify-first 在 n <= 8 上用精确算术测一遍引理 2.3，看有没有边界反例。
验算证书:   /create-certificate-verifier 对 witness/case_12.json 和 scripts/check_witness.py 加一个从原始参数重算的校验技能。
Lean 验收:  /create-lean-verifier 对照 manuscript.md 定理 3.1，给 Formal/Main.lean 里的 Theorem.main 加一个 Lean 4 验收技能。
配模型:     /setup-math-mode
问路:       /math-help 我有一份 20 页组合草稿和一个 Python 穷举脚本，该先审哪一个？
```

</details>

## `math-agent` 和 `statement-auditor` 子代理

主会话选流程、记待办、派子代理。

[`math-agent`](./agents/math-agent.md) 负责推引理、找反例、写验算脚本和 Lean 4 形式化。动手前它会先读完整规则和原题，不接管主流程。

[`statement-auditor`](./agents/statement-auditor.md) 是只读盲审代理，不看证明正文，只对照原题核对最终定理或 Lean 签名是否 1:1 等价。平时由 `formalize` 或 `audit-proof` 调起，不用手动派。

## 原则

共 11 条短技能，每条只管一条数学规则。

<details>
<summary>全部 11 条原则</summary>

| 原则 | 分组 | 规则 |
|---|---|---|
| [statement-fidelity](./skills/principle-statement-fidelity/SKILL.md) | 题面 | 逐项对照原题的对象、定义域、量词和假设；加了前提就写成条件结论。 |
| [primary-source-only](./skills/principle-primary-source-only/SKILL.md) | 题面 | 只审固定版本的原稿、原式、脚本和原论文，不拿摘要或复述顶替。 |
| [scope-matched-evidence](./skills/principle-scope-matched-evidence/SKILL.md) | 题面 | 检查了多大范围就只对多大范围下结论；有限算例和局部 Lean 构建不能冒充全称证明。 |
| [tier-the-claim](./skills/principle-tier-the-claim/SKILL.md) | 题面 | 每条结论标明证据档位；正确性不等于文献新颖性，未查文献前写 `novelty: UNKNOWN`。 |
| [falsify-before-proving](./skills/principle-falsify-before-proving/SKILL.md) | 探索 | 写长证明前先试小例、边界和退化情形，记下失败原因。 |
| [blueprint-before-tactics](./skills/principle-blueprint-before-tactics/SKILL.md) | 探索 | 先写清每条引理需要什么、推出什么，再写长串代数变形或 Lean tactic。 |
| [minimal-rollback](./skills/principle-minimal-rollback/SKILL.md) | 探索 | 共享引理改动或失效时，只撤回依赖这条引理的结果，保住独立成立的部分。 |
| [kernel-over-prose](./skills/principle-kernel-over-prose/SKILL.md) | 验证 | 能精确验算或交给 Lean 内核检查的，就实际去验；明确区分 `decide` 和 `native_decide`。 |
| [explicit-obligations](./skills/principle-explicit-obligations/SKILL.md) | 验证 | 列出未证步骤和漏掉的边界，不按“显然”这类词判错。 |
| [falsifiable-verifier](./skills/principle-falsifiable-verifier/SKILL.md) | 验证 | 验证脚本从原始参数重算；正确例子能过，格式合法的数学错例必须过不了。 |
| [teachable-proof](./skills/principle-teachable-proof/SKILL.md) | 表达 | 把关键步骤写到别人能看懂、能复核。 |

</details>

## 不随本仓分发

`math-mode` 会调用但本仓没有打包的能力：

- 通用协作技能和原则（并行编排、过程简报、写作清理、复盘等）以及代码层的 TLA+ 检查，直接复用 [pstack](https://github.com/cursor/plugins/tree/main/pstack)，逐项清单见 [NOTICE.md](./NOTICE.md)。本仓只管数学定理本身。
- Lean 4 形式化验收需要本机装好 Lean 4 和 Lake。
- 精确计算和求解器按题目需要另装。

同时装好 `pstack` 可以补齐这些外部技能。

## 为什么不靠“查禁词”审证明？

最开始我考虑过仿照 pstack 的 Comment Sicko，做一个专门抓“显然”“同理可得”的审稿代理，后来放弃了。避开几个词对模型太容易了，真正难抓的是 Lean 零 `sorry` 也能过，仔细一看，定理里多了一条原题没有的光滑性假设。我不让审稿代理数“显然”出现了几次，我让它指出哪一步推不出来（[`explicit-obligations`](./skills/principle-explicit-obligations/SKILL.md)），再把定理陈述交给不看证明的盲审代理核对。

## 改成你自己的

`math-mode` 是我做数学研究时的工作流，预算和模型都可以按你的条件换。

运行 [`/setup-math-mode`](./skills/setup-math-mode/SKILL.md)，它会检测当前可用模型，把推理预算和写证明、仿真、对抗审稿等角色的模型映射写进一条全局规则。不配就按默认走，重跑会保留你手动改过的项，各客户端配置路径和生效细节见 [`setup-math-mode`](./skills/setup-math-mode/SKILL.md)。

想看这套流程的来历，见[研究案例](./docs/guide/collaboration-traces.md)和[术语表](./GLOSSARY.md)。

## 来源与许可

参考了 Lauren Tan 的 [pstack](https://github.com/cursor/plugins/tree/main/pstack)（MIT），复用清单见 [NOTICE.md](./NOTICE.md)。
