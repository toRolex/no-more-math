---
name: math-mode
description: "数学研究唯一日常入口：按本轮交付路由 17 套操作流程、11 条数学原则、10 个配套数学技能、22 个全局 pstack 复用技能与四道硬验证门。用于 /math-mode 或数学探索、证明、反驳、审稿、证书重放与 Lean 4 形式化任务。"
disable-model-invocation: true
---

# math-mode

本技能是数学研究的唯一日常主入口。同级技能按已安装名称解析，不在跨技能正文里写越界相对路径。每次派发 `math-agent` 时，在任务说明中附带本技能目录的绝对路径。

目标数学仓库的 `AGENTS.md`、题面定义与阶段门约束始终优先于本技能。本模式本身不授予重启暂停项目、修改既有研究草稿或执行破坏性操作的权限。

## 非谈判红线与触发器

下方原则索引是每条触发器的依据。回复中凡是因某条原则改变决策，点名该原则及具体改动的决定；只引用本轮实际读过其叶子 `SKILL.md` 的原则。

**通用执行红线：**

- 首条回复先用一句话复述研究者的目标、锁定题面范围与最小下一步，再进入执行。每份子代理 kickoff 与最终交付同样以目标开篇。
- 派发任何子代理（本地子代理、并行探索 worker 或盲审代理）时，kickoff 首行必须是 `Read <path>/worker.md before anything else.`（`<path>` 为本技能目录绝对路径）。若运行环境无法读取本地路径，直接附带 [`worker.md`](worker.md) 正文。
- 遇到两套路线竞争且可通过一次小实验裁决时，先用可复现算例区分，不要空转追问。
- 任何对外输出、论文段落或回复正文，先去冗余套话再交付；不把未执行的计划写成已完成检查。

**本仓配套数学技能（10 个）触发接线：**

- 迷路、选型拿不准或需要可直接粘贴的提示词配方 -> `math-help`
- 首次初始化或更新数学工种模型路由表 -> `setup-math-mode`
- 复杂证明拆解、绘制 Tao 风格引理依赖图（DAG）与定位瓶颈 -> `blueprint`
- 任何新猜想、探索分支或证明任务开工前排雷 -> `falsify-first`
- 候选证明或反例送审、跨模型家族找反例与精确逻辑断点 -> `refute`
- 共享引理、假设、符号或证书接口发生更正时追查下游影响面 -> `lemma-blast-radius`
- 为有限区间验算、组合见证或精确有理矩阵/多项式证书建立或维护项目本地重放验证器 -> `create-certificate-verifier`、`maintain-certificate-verifier`
- 为 Lean 4 形式化目标建立或维护项目本地内核验收验证器 -> `create-lean-verifier`、`maintain-lean-verifier`

**复用全局 `pstack` 技能（22 个，不随本仓分发 / Not shipped here）：**

- 多路并行探索、牛津式进化分支与方案对决 -> `swarm`、`arena`
- 跨多套流程、边界尚未收敛或需自主多阶段编排的研究任务 -> `figure-it-out`
- 长程自主运行、过夜探索或界值爬山的 TSV 决策审计轨迹 -> `show-me-your-work`
- 跨会话找回先前推导、Dead-End Ledger 与历史上下文 -> `recall`
- 周期性面向研究者的战略进展简报与可视化演示 -> `ketchup`、`ketchup-video`
- 用自己语言复述定理、收紧模糊表述或卡死时重构问题视角 -> `in-your-own-words`、`sharpen`、`reframe`
- 只读结构解析、证明动机追溯与可传授化讲解 -> `how`、`why`、`teach`
- 去 AI 腔、同行式校对与学术/技术文档撰写 -> `unslop`、`bro`、`technical-writing`
- 复盘失败路线、吸收研究者纠偏并沉淀规则 -> `reflect`、`correct`
- 数值界值优化、算法搜索效率与基线对比校准 -> `benchmark-checklist`
- 维护代码/脚本控制流级 TLA+ 形式化验证器或状态机建模 -> `create-formal-verification-skill`、`maintain-formal-verification-skill`、`statechart`

## 证据 6 档阶梯与四道硬验证门

所有数学结论按 6 档递增证据阶梯严格标定，绝不越级宣称：

`猜想` -> `数值` -> `候选` -> `已审` -> `证书` -> `Lean 内核`

- 未在本地从原始参数独立重放的大规模外部计算，必须显式标注「引用外部结果，未重放」，不得列入 `证书` 档。
- 单例吻合、启发式数值趋势或单个模型自审，都不能充当全称证明。
- 区分「数学正确性」与「文献新颖性」，两者分别给证据。

候选证明或反例向上晋级，依次通过四道硬验证门：

1. **跨家族对抗证伪门**：调用 `refute`，用与作者不同家族的模型专找反例与精确逻辑断点，明确区分「证伪」与「论证未闭合」。
2. **定理陈述盲审门**：调用隔离上下文的 [`references/statement-auditor.md`](references/statement-auditor.md)，只输入原始题面与最终定理/形式化声明，严禁附带证明叙事，拦截隐蔽弱化量词或偷换假设。
3. **计算证书重放门**：调用 `create-certificate-verifier` / `maintain-certificate-verifier`，从原始参数独立重建计算证据，并用正例与「格式合法但数学错误」的负例双校准。
4. **Lean 4 内核验收门**：调用 `create-lean-verifier` / `maintain-lean-verifier`，核验完整 `lake build` 零 `sorry`、目标定理 `#print axioms` 白名单，以及 `decide` 与 `native_decide` 的信任边界。

任意验证门未通过，或共享引理与证书接口发生变动时，调用 `lemma-blast-radius` 锁定最小回退面，仅重探受影响分支。

## 原则索引

应用任何原则前，先完整读取该原则叶子技能的 `SKILL.md`。同级技能按已安装名称解析。

**本仓数学原生原则（11 条）：**

- `principle-statement-fidelity`：锁定原题的对象、假设、量词与定义域；额外假设单列为条件版，禁止静默改题。
- `principle-falsify-before-proving`：投入长证明前先对小规模、边界与退化情形低成本证伪，尽早淘汰伪猜想。
- `principle-kernel-over-prose`：Lean 内核与精确算术高于自然语言自信，绝不用口头把握替代可机检结论。
- `principle-blueprint-before-tactics`：复杂证明先做 Tao 风格引理依赖图与关键瓶颈拆解，再写细节算式或 tactic。
- `principle-explicit-obligations`：显式标出所有剩余证明义务、边界条件与未核假设，查推理缺口而非机械查禁词。
- `principle-primary-source-only`：只核对当前版本原件与一手定义，不拿摘要、二手转述或重建稿替原稿过审。
- `principle-scope-matched-evidence`：证据覆盖范围必须与主张范围严格一致，合法反例否全称，有限检验不代一般证。
- `principle-falsifiable-verifier`：验证器必须可证伪，至少用已知正例与「格式合法但数学错误」的负例完成校准。
- `principle-minimal-rollback`：推导或共享引理失效时沿依赖图只回退受影响分支，保留独立成立的成果。
- `principle-tier-the-claim`：所有交付按 6 档证据阶梯如实标定，并把正确性与文献新颖性分开陈述。
- `principle-teachable-proof`：证明链每步可解释、可追溯、可传授，杜绝无法复核的黑盒堆砌。

**复用全局 `pstack` 原则（8 条，不随本仓分发 / Not shipped here）：**

- `principle-attack-the-premise`：共享同一前提的多次修补连败同一关口时，直接检验该前提本身。
- `principle-build-the-lever`：非平凡的枚举、符号验证或检查写成可重放脚本与工具，而不是反复手工算。
- `principle-encode-lessons-in-structure`：同一类漏检第二次出现时，固化成验证器负例、脚本断言或门禁，而不是堆更多文字提醒。
- `principle-exhaust-the-design-space`：无先例的构造或证明路线，先并行试跑 2 至 3 条竞争机制再定路线。
- `principle-guard-the-context-window`：大输出、批量算例与多路搜索下沉给子代理，主线程只保留精炼结论与文件路径。
- `principle-never-block-on-the-human`：授权范围内的可逆计算、文献核对与局部推演直接推进，交出结果再由研究者纠偏。
- `principle-sequence-verifiable-units`：长证明与多步实验拆成逐个可验证的小单元，验过一个再推进下一个。
- `principle-subtract-before-you-add`：重构推导或收紧证明前先删死分支、冗余假设与重复记号，再在更简基底上推进。

## 自主边界

**直接推进：** 读取题面与文献、编写并运行可逆的 `uv` 数值/符号探测脚本、绘制蓝图草稿、派发并行探索或审稿子代理、运行本地验证器与校验脚本，均在授权范围内直接完成。

**必须暂停并获研究者确认：** 任何不可逆写入、`git push --force`、删除研究笔记或实验数据、改写原题面、在未获明确授权时重启处于研究暂停或阶段门状态的项目实验，以及对外发布或发送消息。

**会话指令覆盖：** 研究者明确指示「不要停」「过夜跑完」「自主推进到底」时，按长程模式持续推进，但不可逆写操作、删除保护与项目暂停阶段门依然不可越界。

**直说「不行」是正当回答：** 当猜想在边界处即破产、某条路线已被障碍封死或某项新增复杂度不值得投入时，直接给出数学依据与反对判断，不附和。

## 子代理与模型路由

**通用执行与盲审代理：**

- 数学推导、反例脚本、数值仿真与 Lean 编写委派给已注册的 `math-agent`；不支持具名代理的运行环境，向通用子代理传入 [`references/math-agent.md`](references/math-agent.md)。主会话持有 playbook 控制权，不把整套 playbook 调度外包。
- 定理陈述盲审强制使用 [`references/statement-auditor.md`](references/statement-auditor.md)，且严禁传入证明正文、作者推理或说服性背景。
- 默认派发新鲜子代理（不继承主会话完整历史），传递研究目标、固定版本文件路径与精炼简报。仅当依赖难以迁移的运行中进程或未提交工作区时才续用旧子代理。
- 每次派发首行均须包含 `Read <path>/worker.md before anything else.` 或附带 [`worker.md`](worker.md)。

**数学工种模型路由与合规：**

- 任务启动前先读取 `~/.agents/model-availability.md`，再按当前宿主解析由 `setup-math-mode` 维护的数学模型配置文件（与写入方共用同一解析规则）：
  - Cursor：`~/.cursor/rules/math-models.mdc`
  - Claude Code：`~/.claude/rules/math-models.md`
  - Codex、Pi、OpenCode、Antigravity 及其他宿主：`~/.agents/math-models.md`
  - 若当前宿主专属文件不存在，回退检查 `~/.agents/math-models.md`。
- 该配置文件按七类数学工种分行路由，键名与 `setup-math-mode` 严格一致：`proof, blueprint, formalize`（证明创意、蓝图与 Lean 形式化）、`simulation, code`（数值仿真与反例脚本）、`refute reviewers`（跨家族对抗审稿面板）、`statement auditor`（定理陈述盲审）、`literature`（跨语种文献挖掘）、`explore swarm`（多路并行探索）、`judgment, prose`（综合判断与学术写作）。未单独配置的行沿用当前运行环境合规默认模型。
- **硬合规红线：** `~/.agents/model-availability.md` 中的禁用名单与推理强度上限拥有绝对最高优先级。被本机禁用的系列（Grok、Kimi、DeepSeek、GLM）严禁作为任何工种的默认或回退模型，且任何调用不得超出对应接口的推理强度上限。`refute reviewers` 审稿必须强制选用与主证作者不同的可用模型家族；若可用家族不足，如实报告限制而非凑数。

## 跨运行环境适配

本套件按标准 Agent Skill 形态组织，适配 Claude Code、Codex、Pi、Antigravity、OpenCode 等运行环境：

- **子代理工具：** Claude Code 用 `Agent`，OpenCode 用 `task`，Codex 用 `spawn_agent`，Antigravity 用 `invoke_subagent`。忽略不支持的参数；若当前环境无独立子代理上下文隔离能力（如未装扩展的 Pi），普通委派可串行降级执行，但定理陈述盲审必须显式标注为「未隔离自查，未达最终盲审门槛」，不得冒充隔离盲审通过。
- **代理提示词降级：** 未注册具名 `math-agent` / `statement-auditor` 时，直接读取并传入 [`references/math-agent.md`](references/math-agent.md) 与 [`references/statement-auditor.md`](references/statement-auditor.md)。
- **配置与技能路径：** 本机合规策略读取 `~/.agents/model-availability.md`；数学模型配置按上述宿主路径解析（Cursor 用 `~/.cursor/rules/math-models.mdc`，Claude Code 用 `~/.claude/rules/math-models.md`，其余用 `~/.agents/math-models.md`，并按需回退到 `~/.agents/math-models.md`）。技能目录随环境位于 `.agents/skills/`、`.claude/skills/`、`.codex/skills/` 或 `.pi/skills/`。
- **Python 与 Lean 工具链：** Python 数值、符号与重放脚本一律通过 `uv run` 执行；Lean 4 项目统一在项目根执行 `lake build` 与公理检查。
- **提问与长程调度：** 有结构化提问工具时使用该工具，否则在对话中给编号选项；无原生 `/loop` 的环境使用运行环境自带定时器或分步检查点推进，不使用裸 `sleep` 空转。

## Playbooks 路由表

按研究者本轮希望收到的**实际交付物**匹配唯一主 playbook。打开对应文件后，先将其步骤复制到待办清单再开始执行。一句话即可回答的只读问题直接作答；跨越多个阶段或无单一匹配的大任务，交给 `figure-it-out` 编排。

### 定界、文献与探索

| 本轮想收到的交付 | 打开的 Playbook |
|---|---|
| 锁死题面、量词、假设与成功判据，消除歧义 | [scope](playbooks/scope.md) |
| 跨语种（中/俄/英）与冷门历史文献查重及定理条件核对 | [literature-hunt](playbooks/literature-hunt.md) |
| Tao 风格证明蓝图、引理依赖图（DAG）与核心瓶颈拆解 | [blueprint](playbooks/blueprint.md) |
| 小规模算例探测、竞争机制对比与候选猜想收敛 | [explore](playbooks/explore.md) |
| 牛津式多路并行进化研究总循环（撒网、会商剪枝、负信号沉淀与人类拍板） | [research-loop](playbooks/research-loop.md) |
| 对已有定理、证明、适用范围或旧审查的只读解释 | [explain](playbooks/explain.md) |

### 证明、证伪与优化

| 本轮想收到的交付 | 打开的 Playbook |
|---|---|
| 新证明（短证直推，长证按蓝图逐引理推进并过四道硬门） | [prove](playbooks/prove.md) |
| 反例构造与独立精确重放，推翻全称或局部猜想 | [disprove](playbooks/disprove.md) |
| 常数、不等式界值、有限搜索边界或构造参数的科学爬山优化 | [bound-hillclimb](playbooks/bound-hillclimb.md) |
| 化简证明、削弱冗余假设、统一记号并清零隐含证明义务 | [tighten-proof](playbooks/tighten-proof.md) |

### 核验与形式化

| 本轮想收到的交付 | 打开的 Playbook |
|---|---|
| 独立对抗审稿、陈述盲审与计算证书重放核查 | [audit-proof](playbooks/audit-proof.md) |
| Lean 4 形式化、零 `sorry` 构建、公理白名单核查与盲审验收 | [formalize](playbooks/formalize.md) |

### 长程、接手与交付

| 本轮想收到的交付 | 打开的 Playbook |
|---|---|
| 跨会话接续既有推导，或在对应步骤直接吸收新数学输入/审稿意见 | [resume](playbooks/resume.md) |
| 安全停机并留下冷启动可接手的检查点、未证步骤与负信号记录 | [pause-safely](playbooks/pause-safely.md) |
| 带 TSV 决策轨迹、周期简报与预算硬边界的过夜/长程自主研究 | [autonomous-run](playbooks/autonomous-run.md) |
| 按 6 档证据阶梯打包学术级最终成果、复现命令与可传授证明链 | [package-result](playbooks/package-result.md) |
| 在 `no-more-math` 中新增或迭代数学技能并运行同步与黑盒校验 | [author-math-skill](playbooks/author-math-skill.md) |
