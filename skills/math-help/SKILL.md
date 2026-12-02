---
name: math-help
description: "数学研究套件向导：解答 no-more-math 配置与用法、帮选 Playbook/功能技能/原则，并给出可直接粘贴的提示词配方。用户输入 /math-help 或咨询该用哪个数学技能时调用。"
disable-model-invocation: true
---

# Math Help

回答关于 `no-more-math` 数学研究技能套件的配置、选型与排障问题，并给出一条可直接复制粘贴的提示词配方。

## 执行边界

- **只答疑，不代跑任务**：用户问的是「怎么用 / 选哪个」，不要擅自启动证明、探索、仿真或形式化任务。
- **直接干活的请求不是咨询**：若用户消息明确要求立即执行研究任务（例如「用 math-mode 证这个引理」），检查当前宿主是否已安装 `math-mode`；已安装则按 `math-mode` 接手，未安装则说明需先完成安装。
- **按名核查，不编造**：引用同仓或全局 `pstack` 技能时，只依据已核实的技能名与职责说明；若某外部技能未安装，明确说明需先安装对应全局 `pstack` 技能。

## 1. 先判断用户处境与环境状态

根据用户问题直接进入对应章节；若意图不明确，只问一次多选题，从以下五项中定位一项：

- 初次配置与模型路由（`setup-math-mode`）
- 用 `math-mode` 启动新研究任务
- 为当前数学场景挑选技能、Playbook 或原则
- 排查研究跑偏、成本过高或结论失真
- 厘清本仓与全局 `pstack` 的分工边界

仅在影响回答时检查并提一句环境状态：

- **缺少数学模型配置文件**（`~/.agents/math-models.md`、Cursor `~/.cursor/rules/math-models.mdc` 或 Claude Code `~/.claude/rules/math-models.md`）：提示尚未按数学工种分工，建议先运行 `/setup-math-mode`（同时遵守本机 `~/.agents/model-availability.md` 禁令与推理上限）。
- **项目缺少计算证书验证器（`verify-*`）**：当问题涉及数值区间、组合反例或精确矩阵/多项式计算证据时，提示可用 `/create-certificate-verifier`。
- **项目含 Lean 4 工程但缺少 `verify-lean-*`**：当问题涉及形式化验收或防语义漂移时，提示可用 `/create-lean-verifier`。

## 2. 极速上手与成本控制

1. **安装分发**：将 `no-more-math` 作为唯一真源，通过绝对路径软链将全部 22 个技能目录（11 功能技能 + 11 数学原则）安装到数学工作区与各课题仓的技能目录。
2. **模型分工**：运行 `/setup-math-mode`，自动探测当前宿主可用模型并写入独立的数学工种模型表（不混用软件工程模型表）。
3. **日常唯一入口**：所有非平凡数学研究任务一律从 `/math-mode` 起手，写清目标命题、约束条件与期望证据档位即可，无需手动拼接长串技能名。

**成本控制要点**：多路并行探索（`research-loop`）与跨家族对抗审稿（`refute`）消耗最高。若想省额度，重跑 `/setup-math-mode` 将默认动态预算调低、缩短 `refute reviewers` 席位（至少保留 2 个不同家族）、或将轻量角色设为 `inherit-parent` / `auto`。

## 3. 本仓 11 个功能技能速查

日常默认走 `math-mode` 自动编排；仅在需要单独执行某个硬门禁或专项动作时直接点名对应技能：

| 场景 | 技能名 | 职责 |
|---|---|---|
| 发起任意非平凡数学研究任务 | `math-mode` | 唯一日常主入口，路由 17 套 Playbooks、挂载原则与 `pstack` 协作钩子 |
| 迷路、选型、索要提示词配方 | `math-help` | 本向导技能，只给路线与配方，不代跑任务 |
| 按数学工种配置合规模型与预算 | `setup-math-mode` | 探测可用模型、遵守本机禁令与推理上限、写入 `math-models.md` |
| 复杂定理先拆引理依赖图（DAG） | `blueprint` | Tao 风格蓝图设计，定义接口、关键路径与证伪检查点 |
| 证明前先低成本找反例排雷 | `falsify-first` | 小规模枚举、边界/退化探测、符号/SMT 反例搜索与负信号入账 |
| 跨模型家族对抗证伪审稿 | `refute` | 仅审原件，只留反例或精确逻辑断点，严格区分「证伪」与「论证未闭合」 |
| 共享引理/假设改动查下游波及 | `lemma-blast-radius` | 沿真实依赖图追查受污染定理，保留清白成果，锁定最小回退边界 |
| 生成项目本地计算证书重放技能 | `create-certificate-verifier` | 原参数独立重建、禁用 `assert`、强制正例 + 数学错负例双校准 |
| 同步维护既有计算证书验证技能 | `maintain-certificate-verifier` | 区分验证器漂移与数学结论失效，重跑正负校准后更新同步点 |
| 生成项目本地 Lean 4 验收技能 | `create-lean-verifier` | 完整编译零 `sorry`、公理白名单、`decide`/`native_decide` 审计与盲审 |
| 同步维护既有 Lean 4 验收技能 | `maintain-lean-verifier` | 稿件与 Lean 双侧变动核对，区分 API 漂移与静默陈述弱化 |

### 易混概念辨析

- `blueprint` vs `falsify-first`：前者先把大定理拆成可验收的引理 DAG 与检查点；后者专门针对具体猜想或高风险引理做低成本反例探测。
- `refute` vs `statement-auditor`：`refute` 读完整证明原件，多家族对抗找反例与逻辑断点；`statement-auditor` 是上下文隔离的只读盲审代理，严禁读证明叙事，只核对原题面与最终定理/Lean 签名是否 1:1 等价。
- `create-certificate-verifier` vs `create-lean-verifier` vs `pstack` 的 `create-formal-verification-skill`：计算证书（有限区间、组合见证、精确有理矩阵/多项式）用 `create-certificate-verifier`；Lean 4 定理形式化用 `create-lean-verifier`；纯软件代码/并发/脚本控制流的 TLA+ 协议验证继续用全局 `pstack` 的 `create-formal-verification-skill`。

## 4. 17 套 Playbooks 分类索引（在 `math-mode` 内按需路由）

Playbooks 是 `math-mode` 内部的流程清单，无独立斜杠命令；在 `/math-mode` 中说明任务即可自动匹配：

- **定界、文献与探索（6）**：
  - `scope`：锁死题面、量词顺序、定义域与退化边界。
  - `literature-hunt`：跨语种（中/俄/英等）与冷门历史文献查重及定理条件核对。
  - `blueprint`：构建 Tao 风格引理依赖图（DAG）。
  - `explore`：单路或轻量探索，快速试探结构、算例与可行路径。
  - `research-loop`：牛津式多路进化总循环（并行撒路 -> 数值/符号快跑 -> 定时群体会商剪枝 -> Dead-End Ledger 沉淀负信号 -> `ketchup` 人类周期拍板 -> 幸存路线分裂衍生）。
  - `explain`：把复杂证明、构造或障碍讲成可追溯、可传授的清晰讲解。
- **证明、证伪与优化（4）**：
  - `prove`：针对明确引理或定理推进严密证明并过验证门。
  - `disprove`：专注构造并独立核实满足全部假设的反例。
  - `bound-hillclimb`：在严格验证约束下持续收紧常数、阶数或不等式界。
  - `tighten-proof`：精简冗长证明、消除多余假设、压缩依赖链。
- **核验与形式化（2）**：
  - `audit-proof`：对候选证明/稿件执行原件审计、`refute` 对抗与证书核验。
  - `formalize`：将已通过前置检查的蓝图与证明落入 Lean 4 并走内核验收与陈述盲审。
- **长程、接手与交付（5）**：
  - `resume`：无损恢复中断或跨会话研究，先读现行状态与 Dead-End Ledger。
  - `pause-safely`：在长程研究暂停前落盘进度、未闭合义务与恢复入口。
  - `autonomous-run`：在明确验收条件与周期节点下执行长程自主推进。
  - `package-result`：按 6 档证据阶梯（`猜想 -> 数值 -> 候选 -> 已审 -> 证书 -> Lean 内核`）分级打包交付物与复现命令。
  - `author-math-skill`：按本仓规范新增或修订数学技能并过黑盒校验。

## 5. 11 条数学原生原则（口头点名即可纠偏）

原则均为只读叶子技能（`disable-model-invocation: true`），无需手动触发；发现代理走偏时直接点名原则即可：

- `principle-statement-fidelity`：题面保真，严防偷换假设或弱化量词。
- `principle-falsify-before-proving`：反例先行，坏点子前置排雷。
- `principle-kernel-over-prose`：形式化内核与精确算术高于自然语言自信。
- `principle-blueprint-before-tactics`：蓝图与引理 DAG 先于冗长算式与 Lean tactic。
- `principle-explicit-obligations`：显式标出缺失证明义务，查推理缺口而非机械查禁词。
- `principle-primary-source-only`：只审原件，不拿摘要或转述替原稿过审。
- `principle-scope-matched-evidence`：证据覆盖范围必须与主张范围严格一致。
- `principle-falsifiable-verifier`：校验器必须可证伪，含数学错负例必红。
- `principle-minimal-rollback`：精准回退，沿依赖图只清受污染下游。
- `principle-tier-the-claim`：按 6 档证据阶梯标定结论，区分正确性与文献新颖性。
- `principle-teachable-proof`：每步可解释、可追溯、可传授，杜绝黑盒堆砌。

## 6. 不随本仓分发（`Not shipped here`）的全局 `pstack` 能力

`no-more-math` 坚持零重复造轮子，直接复用全局已安装的 22 个 `pstack` 功能技能与 8 条通用原则：

- **并发与长程调度**：`swarm`（多路切片/竞速）、`arena`（多模型同题对照合并）、`figure-it-out`（复杂任务一次性严谨编排）、`show-me-your-work`（决策轨迹记录）。
- **记忆与进展同步**：`recall`（跨会话追回）、`ketchup`（周期决策简报）、`ketchup-video`（短片化进展汇总）。
- **问题澄清与探究**：`in-your-own-words`（复述确认意图）、`sharpen`（加深提示词）、`reframe`（借邻域专业术语重构）、`how`（查现有实现）、`why`（追历史动因）、`teach`（浅出讲解）。
- **写作、复盘与工具链**：`unslop`（去 AI 腔）、`bro`（大白话重述）、`technical-writing`（文档规范）、`reflect`（会话沉淀改技能）、`correct`（防重复犯错）、`benchmark-checklist`（性能/数值基准核查）。
- **代码/协议级形式化验证**：`create-formal-verification-skill`、`maintain-formal-verification-skill`、`statechart`（仅用于代码与脚本控制流的 TLA+ 验证，不替代本仓计算证书或 Lean 验证）。
- **8 条全局通用原则**：`principle-attack-the-premise`、`principle-build-the-lever`、`principle-encode-lessons-in-structure`、`principle-exhaust-the-design-space`、`principle-guard-the-context-window`、`principle-never-block-on-the-human`、`principle-sequence-verifiable-units`、`principle-subtract-before-you-add`。

## 7. 可直接粘贴的提示词配方

根据用户目标挑最贴切的一条改写后给出（每次回复最多给 1 条，除非用户要求全表）：

**开题定界 + 文献查重 + 蓝图**：
```text
/math-mode 对命题 <粘贴原题面> 先做 scope 定界和 literature-hunt（含中俄英关键文献与已知等价表述），确认无直接反例后产出 Tao 风格 blueprint DAG，先不进入长证明。
```

**多路进化探索（牛津式总循环）**：
```text
/math-mode 启动 research-loop 攻关 <课题/猜想>：先分 3 条独立路线做 falsify-first 与半小时级精确验算，定时会商剪枝并把淘汰路线写入 Dead-End Ledger，收敛到关键决策点后用 ketchup 向我汇报，由我决定保留或分叉。
```

**候选证明硬核对抗审计**：
```text
/refute 审查 <proof.tex 或 notes.md 的路径与定理编号>：只读原件，启动跨家族对抗审稿，只保留附带独立核实反例或精确行号逻辑断点的实质异议，并明确区分「证伪」与「论证未闭合」。
```

**共享引理修改后的精准回退**：
```text
/lemma-blast-radius 引理 <Lemma X> 的假设从 <旧条件> 改为 <新条件>（见 <文件路径>），沿真实依赖图追查所有下游定理与脚本，区分已失效、需复核与清白保留分支，给出最小回退边界。
```

**生成计算证书 / Lean 4 项目验证器**：
```text
/create-certificate-verifier 为 <定理/主张> 的计算见证（见 <参数与脚本路径>）建立独立重放验证技能，要求原参数独立重建并附带格式合法但数学错误的负例校准。
```
```text
/create-lean-verifier 为本仓 Lean 4 目标定理 <Namespace.TheoremName>（对照稿件 <文件路径>）建立项目本地验收技能，覆盖全量编译零 sorry、公理白名单、decide/native_decide 审计与 statement-auditor 陈述盲审。
```

## 8. 常见翻车与即时纠偏

| 症状 | 纠偏办法 |
|---|---|
| 还没验证猜想真假就开始写长证明 | 喊停，点名 `principle-falsify-before-proving`，先跑 `/falsify-first` |
| 证明里用「显然 / 易见」跳过关键难点 | 点名 `principle-explicit-obligations`，要求列出每一条缺失证明义务 |
| Lean 过了编译但改弱了原题假设 | 立刻调用 `statement-auditor` 做上下文隔离盲审，对照 `principle-statement-fidelity` |
| 结论把数值算例当定理写进报告 | 点名 `principle-tier-the-claim` 与 `principle-scope-matched-evidence`，降级到真实证据档位 |
| 一个引理出错后代理准备重写整篇论文 | 喊停，跑 `/lemma-blast-radius` 按 `principle-minimal-rollback` 锁定最小回退面 |
| 新配的 `math-models.md` 未生效 | Cursor / Claude Code 需开新会话加载规则；其余宿主确认文件已写入正确路径且无语法错误 |

## 回复规范

先给直接答案，再附最多一条按用户当前处境改写好的提示词代码块，保持简练，除非用户明确要求查看完整清单。
