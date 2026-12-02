---
name: setup-math-mode
description: "配置 no-more-math 的数学工种模型路由与推理预算。自动探测当前宿主可用模型，严格遵守本机模型可用性禁令与推理强度上限，写入独立的数学模型配置文件（math-models.md）。用于 /setup-math-mode、配置数学模型或调整数学研究预算。"
---

# Setup Math Mode

为 `no-more-math` 写入独立的数学工种模型配置文件（与软件工程的 `pstack-models.md` 相互隔离），每行对应一个数学工种角色：

- **Cursor**：`~/.cursor/rules/math-models.mdc`（always-applied 规则）
- **Claude Code**：`~/.claude/rules/math-models.md`（always-loaded 规则）
- **Codex、Pi、OpenCode、Antigravity 及其他宿主**：`~/.agents/math-models.md`

下文「配置文件」均指当前宿主对应的上述路径。

## 写入前安全门（必须先查，写入前再复查）

在执行任何修改前，先检查配置文件路径的状态：

1. 若目标路径是**符号链接（symlink）**或属于受管规则（例如由 fleet 统一托管），**绝不覆盖、替换或穿透软链写入**；报告其实际目标与管理来源并停止，交由受管维护流程处理。
2. 若已存在人工维护的 `# budget: dynamic` 策略文件，禁止擅自覆盖为静态固定预算，先完整读取并向用户确认要保留或调整哪些行。
3. 实际写入前再复查一次路径状态，防止中途被外部变更。

## 执行步骤

### 1. 读取本机模型可用性策略（最高优先级）

若本机存在 `~/.agents/model-availability.md`，完整读取并无条件执行其中所有限制：

- **禁用模型红线**：Grok、Kimi、DeepSeek、GLM 全系列均禁用，任何时候都不得写入默认、备选或回退位置。
- **通道与额度限制**：遵守本机对特定厂商通道与额度的限制（例如禁用已过期的 Claude Code 通道；额度受限模型未经用户明确点名或显式配置，不作为默认或回退）。
- **推理强度上限（零例外）**：所有模型任何时候均不得开启当前接口的最高推理强度（例如遵循本机规则中的上限：GPT-6 封顶 `xhigh`，Gemini 4 封顶 `high`，Antigravity `claude-opus-5-5` 封顶 `medium`）。

### 2. 探测当前宿主真实可用模型

枚举当前会话中可实际传给子代理的模型 slug；若当前宿主提供列出已授权模型的 CLI 或 API，优先读取以确保完整。

- 若无法自动探测，请用户粘贴当前可用模型清单。
- **绝不写入任何未在当前宿主实测确认可用的真实模型 slug**。
- 别名 `inherit-parent` 与 `auto` 始终合法（含义：该角色沿用主会话模型，调用子代理时省略显式模型参数），即便不在探测清单中也允许写入。

### 3. 加载当前配置状态

若配置文件已存在，读取其中的 `# budget` 声明与各角色行作为当前基线：

- 保留用户已明确选定且当前仍合规可用的配置。
- 标记任何**不在探测集合中**或**违反本机禁用政策**的旧项，明确告知用户哪些条目不可用、必须替换或删除（不要静默替换）。
- 若配置文件不存在，基于当前宿主探测到的合规模型构造初始推荐草案（不得写死不可用或被禁用的模型）。

### 4. 选择推理预算并映射 7 个数学工种角色

**(a) 确认推理预算模式**

优先使用当前宿主的结构化提问工具询问用户偏好（若已有配置则点明当前模式）：

- `dynamic (推荐)`：动态按难度与用户参与度选档（默认 `medium`），模型 ID 与 effort 分开设置，每档均受 `~/.agents/model-availability.md` 上限封顶。
  - `low`：快速反例脚本草拟、格式检查、轻量查询。
  - `medium`：常规引理推导、日常仿真、标准审计（未说明时默认此档）。
  - `high`：高难证明攻关、跨家族对抗审稿、深入陈述盲审、复杂蓝图拆解。
  - `xhigh`：仅限极少数困难任务且用户明确要求端到端自主完成（且仅用于接口最高档高于 `xhigh` 的模型）。
- `large`：整体偏向高推理档（各模型仍严守合规上限，绝不触顶接口最高档）。
- `medium`：常规平衡档。
- `small`：低开销快速迭代档。

**(b) 映射 7 个精确数学工种角色**

逐一确认以下 7 个精确键名，向用户展示推荐模型与原因，允许整体确认或逐行改写：

1. `proof, blueprint, formalize`：单值。负责高难证明创意、Tao 风格引理蓝图与 Lean 4 形式化策略。优先选当前最强数学推理合规模型。
2. `simulation, code`：单值。负责小规模枚举、数值仿真、符号/SMT 反例脚本与计算证书重放代码。优先选强代码与数学计算合规模型。
3. `refute reviewers`：**逗号分隔列表**。`refute` 技能为列表每项启动一个独立对抗审稿子代理。**硬约束：列表必须至少跨越两个不同模型家族**（例如 GPT 系列 + Gemini 系列），防止单一家族盲区共振。
4. `statement auditor`：单值。负责隔离证明叙事的定理陈述盲审（`statement-auditor`）。优先选强逻辑审慎模型，尽量与 `proof, blueprint, formalize` 不同家族。
5. `literature`：单值。负责跨语种（中/俄/英等）与冷门历史文献查重与定理条件核对。优先选长上下文检索与多语种能力强的合规模型。
6. `explore swarm`：单值。负责 `research-loop` 多路并行探索的默认工人模型（具体并发路数由 Playbook 决定）。优先选性价比与吞吐均衡的合规模型。
7. `judgment, prose`：单值。负责群体会商剪枝、综合证据分级、可读性讲解与交付打包。

### 5. 写入前合规校验

写入前逐项断言，任一项不通过必须暂停并重新向用户确认：

- 所有非别名模型 slug 均存在于第 2 步实测可用集合中。
- 零禁用家族出现（严格遵守 `~/.agents/model-availability.md`，无任何被禁用系列混入默认或列表）。
- 所有模型与 effort 组合均不超过当前接口合规上限。
- `refute reviewers` 至少包含 **2 个不同模型家族**（若某席位为 `inherit-parent` 或 `auto`，需明确提醒用户其真实家族取决于主会话模型，不可借两个别名伪装跨家族）。
- 除 `refute reviewers` 外，其余 6 个角色均为单值模型或别名。
- 再次复查目标文件路径不是软链且未被外部受管替换。

### 6. 幂等写入配置文件

整文件重写配置文件以保证重复运行幂等。仅在 Cursor 的 `.mdc` 文件顶部加 YAML frontmatter，其余宿主省略 frontmatter。

以下为文件结构模板（其中模型 ID 仅为合规格式示例，实际写入时**必须替换为第 2 步实测探测并经用户确认的可用 slug**）：

```text
---
description: no-more-math per-role mathematical model choices (overrides skill defaults)
alwaysApply: true
---
# no-more-math model configuration. One line per role; comma-separated values are model lists.
# 独立于软件工程模型表；调用前始终遵守 ~/.agents/model-availability.md 的禁令与推理强度上限。
# 禁用模型绝不列入默认或回退；不可用时报告并交由用户决定，不静默替换。
# `inherit-parent` / `auto` 沿用主会话模型；删除某行则回退到技能默认合规选择。
# budget: dynamic (default medium)
# effort 与模型 ID 分开设置：low 轻量快跑 | medium 常规默认 | high 高难推导与硬门禁 | xhigh 仅限用户明确要求的极难端到端任务且须低于接口最高档。
# refute reviewers 必须至少跨越两个不同模型家族。

proof, blueprint, formalize: gpt-6.2-astra
simulation, code: gemini-4-neon
refute reviewers: gpt-6.2-sol, gemini-4-neon
statement auditor: gpt-6.2-sol
literature: gemini-4-hydrogen
explore swarm: gpt-6.1-terra
judgment, prose: gemini-4-hydrogen
```

### 7. 确认生效方式

向用户报告实际写入的文件路径与最终 7 个角色映射：

- Cursor 与 Claude Code 的规则在**新会话**中自动加载生效。
- Codex、Pi、OpenCode、Antigravity 及其他宿主在 `math-mode`、`refute` 等技能解析数学模型时直接读取该文件。
- 随时可重新运行 `/setup-math-mode` 更新配置。

### 8. 可选引导：生成项目本地数学验证器（只问一次，不强推）

检查当前工作仓库后，仅针对缺失项各简短询问一次；用户拒绝则立即结束，不追问：

1. **计算证书验证器**：若仓库存在数值/区间/组合/有理矩阵计算脚本或见证数据，但项目技能目录尚无 `verify-*` 证书重放技能，询问：「需要用 `create-certificate-verifier` 为当前课题生成一个独立重放、带正负校准的计算证书验证技能吗？」同意则调用 `create-certificate-verifier`。
2. **Lean 4 验收技能**：若仓库存在 `lakefile.lean` 或 `lakefile.toml`，但尚无 `verify-lean-*` 技能，询问：「需要用 `create-lean-verifier` 为当前 Lean 4 目标定理生成包含全量零 `sorry`、公理白名单、`decide`/`native_decide` 审计与陈述盲审的本地验收技能吗？」同意则调用 `create-lean-verifier`。
