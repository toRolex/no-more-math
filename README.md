# no-more-math

我是 ROLEX。我用 agent 找反例、拆引理，也拿它审稿和写 Lean。

最耗时间的不是让它写推导，而是它几分钟写完一页看起来很顺的证明，我还得逐行确认它到底证了什么，哪儿只代了几个数，哪儿偷偷加了假设。

我把这套做法收进了 `math-mode`。先试小例，再写证明；交稿时注明哪一步没证，哪些结果有验算。

遇到难题可以分几路同时试。跑不通的路线带着具体反例记进失败记录，后面的分支不用重复走同一条死路。

写证明和审证明可以用不同模型；对抗审稿至少用两个模型家族。

## 安装

在你要做数学的项目目录运行（本仓为私有，需要仓库读取权限和可用的 GitHub 认证）：

```bash
npx skills add toRolex/no-more-math
```

安装器询问时，选全部 22 个技能和你用的客户端。

已经克隆了本仓、想让几个项目共用同一份技能时，在本仓根目录用 `uv` 先预演：

```bash
uv run python scripts/install_symlinks.py \
  --target /path/to/project-a/.agents/skills \
  --target /path/to/project-b/.agents/skills \
  --backup-dir /tmp/no-more-math-backup-$(date +%F) \
  --dry-run
```

把 `--target` 换成实际技能目录。确认预演结果后，去掉 `--dry-run` 再运行；装到多个项目时，每个目录传一个 `--target`。替换同名技能前，脚本会先备份原条目（已有软链按链接本身备份），其他技能目录不动。

Claude Code 和 Cursor 用 `/` 选技能（`/math-mode`、`/math-help`、`/setup-math-mode`），Codex 用 `$`（`$math-mode`、`$math-help`、`$setup-math-mode`）。

不用先装 `pstack`，可以直接用 `falsify-first` 找反例，或用 `blueprint` 拆引理。`math-mode` 的部分流程会调用外部技能，找不到且没有替代步骤时会指出缺项，见[不随本仓分发](#不随本仓分发)。

## 上手

装完直接选 [`/math-mode`](./skills/math-mode/SKILL.md)（Codex 里选 `$math-mode`），先试一道不用文件的只读短问：

```text
# Claude Code / Cursor
/math-mode 一行回答：为什么 diag(1, 0) 是半正定但不可逆？只读，不改文件。

# Codex
$math-mode 一行回答：为什么 diag(1, 0) 是半正定但不可逆？只读，不改文件。
```

需要自定义模型、调整预算，或启用跨家族对抗审稿时，运行 [`/setup-math-mode`](./skills/setup-math-mode/SKILL.md)（Codex 里选 `$setup-math-mode`）。在 Cursor 和 Claude Code 里，配完后新开一个会话生效。

第一次用看[使用指南](./docs/guide/README.md)；拿不准选哪个技能时问 [`/math-help`](./skills/math-help/SKILL.md)（Codex 里用 `$math-help`）。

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

选中 `math-mode` 后，它会按任务选一套 [playbook](./skills/math-mode/playbooks/)：

1. 按顺序把步骤放进待办列表。
2. 走到对应步骤时，按路径读取用到的技能和原则文件。
3. 给每条结论标明证据档位（`Conjecture`、`Numerical`、`Candidate`、`Audited`、`Certificate`、`Lean Kernel`），把“找到反例证伪了”和“这一步还没证完”分开写清。

完整规则和路由表在 [`skills/math-mode/SKILL.md`](./skills/math-mode/SKILL.md)。以目标仓的 `AGENTS.md`、已固定的原题和项目暂停规定为准；项目已经暂停时，选 `math-mode` 也不会自动恢复。

## 技能

想单独做某一步，可以直接选下面的技能：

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

主会话选流程、记待办、派子代理。[`math-agent`](./agents/math-agent.md) 负责推引理、找反例、写精确验算脚本或 Lean 4 形式化，动手前先读 [`worker.md`](./skills/math-mode/worker.md)、`math-mode` 规则和原题，不接管主流程。

[`statement-auditor`](./agents/statement-auditor.md) 是只读盲审代理，核对最终陈述与原题是否 1:1 等价。Lean 写 tactic 前先预审签名及其依赖的自定义定义（Mode 1）。终审（Mode 2）也适用于自然语言定理；只有 Lean 终审额外需要 `lake build` 状态、目标定理的 `#print axioms` 输出和 `decide`/`native_decide` 使用摘要，缺一项即 `BLOCKED`。两种模式都不看证明正文或作者辩解。平时由 `formalize` 或 `audit-proof` 调起，不用手动派。

没有具名代理时，可把随技能附带的提示词交给通用子代理；终审仍须隔离上下文，没有隔离能力的自查不能算作最终盲审。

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

通用协作（并行编排、过程简报、提问教学、写作复盘等 22 个技能和 8 条原则）以及脚本控制流的 TLA+ 检查，直接用 [pstack 0.15.50](https://github.com/cursor/plugins/tree/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack) 的原件，逐项清单见 [NOTICE.md](./NOTICE.md)。本仓的 [`/create-lean-verifier`](./skills/create-lean-verifier/SKILL.md) 只管数学定理本身。

跑 Lean 验收需要本机有 Lean 4、Lake 和项目依赖；Python 验算用 `uv`，Z3 等求解器按题目另装。此外，对抗审稿需要至少两个合规模型家族，最终盲审需要隔离子代理。

没装 `pstack` 时，部分步骤有本地替代（例如 `research-loop` 的普通委派、本地日志和直接汇总），没有替代的步骤会点名报缺项。要运行依赖 `pstack` 的步骤，请安装对应的外部技能。对抗审稿、最终盲审和 Lean 验收仍有各自的前置条件。

## 为什么不靠“查禁词”审证明？

最开始我考虑过仿照 pstack 的 Comment Sicko，做一个专门抓“显然”“同理可得”的审稿代理，后来放弃了。避开几个词对模型太容易了，真正难抓的是 Lean 零 `sorry` 也能过，仔细一看，定理里多了一条原题没有的光滑性假设。我不让审稿代理数“显然”出现了几次，我让它指出哪一步推不出来（[`explicit-obligations`](./skills/principle-explicit-obligations/SKILL.md)），再把定理陈述交给不看证明的盲审代理核对。

## 改成你自己的

我把写证明和审证明分开配了不同模型，预算和角色都可以按手头条件改。

跑 [`/setup-math-mode`](./skills/setup-math-mode/SKILL.md)（Codex 里用 `$setup-math-mode`），它会先读本机 `~/.agents/model-availability.md`（若存在），再检测当前可用模型，把预算和 7 个角色键写进独立配置文件：Cursor 在 `~/.cursor/rules/math-models.mdc`，Claude Code 在 `~/.claude/rules/math-models.md`，其他客户端在 `~/.agents/math-models.md`（Cursor 和 Claude Code 的专用文件不存在时会回退读 `~/.agents/math-models.md`）。

派子代理时会读取这份配置；省略某一行就回退到当前客户端的合规默认或父模型，不过 `refute reviewers` 始终要求至少两个不同合规模型家族，凑不齐就报告缺项，不降成单家族审稿。重跑 `/setup-math-mode` 会保留仍可用的手动配置，标出失效或被禁用的条目让你换；遇到手工维护的 `# budget: dynamic` 策略会先确认要保留的行；写入目标如果是软链或外部托管的规则文件，会停下并报真实路径，不覆盖。

如果你要改本仓内容：除 `setup-math-mode` 外，其余 21 个技能在 frontmatter 里设了 `disable-model-invocation: true`，并附带 Codex 的 `allow_implicit_invocation: false` 策略，需要显式选用。改过根目录 `agents/*.md` 后运行 `uv run python scripts/sync_resources.py` 同步代理提示词；提 PR 前运行 `uv run python scripts/validate_suite.py` 检查包结构、同步状态和链接。

这些规则是怎么来的，见[研究案例](./docs/guide/collaboration-traces.md)和[术语表](./GLOSSARY.md)。

## 来源与许可

本仓参考了 Lauren Tan 的 [pstack 0.15.50](https://github.com/cursor/plugins/tree/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack)（上游采用 MIT 许可），逐项来源见 [NOTICE.md](./NOTICE.md)。本仓暂未开源，未声明项目许可证。
