# 牛津式多路进化研究总循环（Research Loop）

面向中长程难题的旗舰级研究闭环：Lead Agent 多路并行探索、半小时级数值/符号快验、定时群体会商剪枝、负信号台账反哺、人类周期战略拍板与四道硬门验收。

## 适用场景

- 单一路线难以一次打通的开放问题、核心猜想或硬骨头引理，需要并行试探多条独立机制并动态演化。
- 需要把坏点子系统沉淀为全队共享的边界反例与障碍知识，避免反复踩坑。
- 已完成基本定界（[scope.md](scope.md)），并建议先过一轮 [literature-hunt.md](literature-hunt.md) 与初版 [blueprint.md](blueprint.md)。

## 步骤

### 阶段 0：前置对齐与蓝图初始化

1. 锁定精确题面、目标 Claim Tier 与总算力/轮次预算；核对目标子仓的 `AGENTS.md` 与阶段门约束，确保不存在未解禁的暂停限制。
2. 跑前置查重（[literature-hunt.md](literature-hunt.md)）与初版引理依赖图（[blueprint.md](blueprint.md)），并初始化本课题的 **Dead-End Ledger（负信号台账）**（记录被淘汰思路、触发反例、障碍类型与适用范围）及 `show-me-your-work` 决策轨迹表（若当前环境未安装全局 `pstack`，改为直接在课题本地维护同名 Markdown/TSV 台账并标明未装 `pstack`）。

### 阶段 1：Lead 撒网（多路独立并行探索）

3. Lead Agent 依据当前蓝图瓶颈，先沿用 [../SKILL.md](../SKILL.md) 按当前宿主解析的数学模型配置（含 `~/.agents/math-models.md` 回退规则）并按 `~/.agents/model-availability.md` 校验 `explore swarm` 席位，再并行派出 `N` 条（通常 2 至 4 条）**机制真正不同**的独立路线：
   - 若解析得到具体模型 slug，调用 `swarm` 或 `arena` 时必须将该数学席位与 effort 作为显式参数传入以覆盖 `pstack` 默认槽位；
   - 若配置为别名 `auto` 或 `inherit-parent`，须按 `setup-math-mode` 约定省略显式模型参数以继承主会话模型；
   - 若所用 `swarm` / `arena` 无法接受显式覆盖、在省略模型参数时会改用其自身默认模型，或未安装全局 `pstack`，则由 Lead 直接按上述已解析规则派发隔离 worker（无并发能力时串行降级并如实报告）。
4. 每条 worker 的 kickoff 首行必须为 `Read <path>/worker.md before anything else.`，明确各自独立写入路径（禁止写冲突），并注入当前最新的 Dead-End Ledger 摘要，要求不得重复已知死胡同。原则：`principle-guard-the-context-window`、`principle-exhaust-the-design-space`。

### 阶段 2：单路 4 步微循环（每条 Branch 独立执行）

5. 每条探索分支严格执行 4 步闭环，单轮控制在半小时级可验收粒度：
   - **Step A（反例先行）**：调用 `falsify-first`，先对本分支核心子猜想/中间引理做小规模、边界与退化情形排雷。
   - **Step B（定向推进）**：按分支定位执行局部推演（[prove.md](prove.md)）、反例构造（[disprove.md](disprove.md)）或界值爬山（[bound-hillclimb.md](bound-hillclimb.md)）。
   - **Step C（半小时级数值/符号快验）**：用 `uv run` 脚本执行精确算术、符号化简或小阶暴力枚举，把直觉落到可重放数据；脚本同时打印检查范围与错误计数。
   - **Step D（自检收敛）**：显式标出本分支第一处未证义务、当前 Claim Tier、所需额外假设及复现命令，提交结构化分支简报给 Lead。原则：`principle-explicit-obligations`、`principle-sequence-verifiable-units`。

### 阶段 3：定时群体会商剪枝与负信号沉淀（Council Pruning）

6. 到达预定检查点后，Lead 暂停新派发，收回所有在途分支简报，组织群体会商剪枝（可结合 `arena` 横向对比或按 `judgment, prose` 路由汇总；缺装 `arena` 时由 Lead 直接按统一淘汰门槛逐路裁决）：
   - **剪枝标准**：已被反例击穿、遇到本质障碍、额外假设过强且无法消去、或连续多轮无实质进展的分支立即淘汰。
   - **坏点子转负信号**：每条被淘汰分支必须提炼至少一条可复用教训（具体反例参数、失效的中间不等式或结构障碍），写入 **Dead-End Ledger**，并在下一轮前广播回馈给所有幸存与新建 worker。
   - 原则：`principle-attack-the-premise`、`principle-encode-lessons-in-structure`。

### 阶段 4：人类周期战略拍板（Human Strategic Checkpoint）

7. 每完成 1 至 2 轮群体剪枝，或出现重大路线分叉时，调用 `ketchup` 向研究者提交聚焦决策的短简报（若未安装全局 `ketchup`，直接按以下三项结构输出决策摘要）：
   - 当前幸存路线的最新 Claim Tier 与核心突破；
   - 新增 Dead-End Ledger 条目（哪些路已被证明走不通及原因）；
   - 下一步备选动作（保留推进 / 终止止损 / 对最有希望的幸存路线分裂衍生子分支）。
8. 获得研究者战略拍板（或在明确授权的过夜自主模式下按既定预算规则推进）后，将幸存路线分裂衍生为更细的子分支，带着更新后的蓝图与 Dead-End Ledger 回到阶段 1。

### 阶段 5：四道硬门验收与精准局部回退

9. 一旦某条分支产出完整的候选证明、反例见证或可机检构造，立即停止纯探索，送入四道硬验证门（详见 [audit-proof.md](audit-proof.md) 与 [formalize.md](formalize.md)）：
   1. `refute` 跨家族对抗证伪审稿；
   2. [../references/statement-auditor.md](../references/statement-auditor.md) 隔离上下文陈述盲审；
   3. `create-certificate-verifier` / `maintain-certificate-verifier` 原始参数独立重放；
   4. `create-lean-verifier` / `maintain-lean-verifier` 零 `sorry` 与公理白名单内核验收（若目标含形式化）。
10. **失败即精准局部回退**：任意验证门打回或共享引理变更时，严禁推倒重来；立即调用 `lemma-blast-radius` 沿蓝图 DAG 锁定最小受污染子图，把失败原因写入 Dead-End Ledger，仅针对受影响引理重开探索分支。原则：`principle-minimal-rollback`。
11. 全部目标验证门通过后，转入 [package-result.md](package-result.md) 打包交付。

## 验收出口

- **若收敛产出成果**：交付通过相应硬验证门的结论与精确 Claim Tier、完整蓝图 DAG、更新后的 Dead-End Ledger 与 `show-me-your-work` 轨迹路径。
- **若到达预算或战略止损**：按 [pause-safely.md](pause-safely.md) 交出当前最高进展分支的第一处未证义务、完整 Dead-End Ledger 与可直接续跑的下一轮建议，不虚报进展。
