---
name: blueprint
description: "Tao 风格证明蓝图与引理依赖图（Blueprint DAG）设计。在投入长篇推导或 Lean tactic 之前，锁定核心定义、精确主定理陈述、微引理依赖有向无环图、关键路径与前置证伪检查点。用于 /blueprint 或拆解复杂证明结构。"
disable-model-invocation: true
---

# Blueprint

在动笔做重型推导、大规模计算或写 Lean tactic 之前，先建立一张结构清晰、接口严密、可逐个验收的 Tao 风格证明蓝图（Blueprint DAG）。

遵循原则：`principle-blueprint-before-tactics`、`principle-statement-fidelity`、`principle-explicit-obligations`、`principle-teachable-proof`。

## 适用时机与禁止事项

- **何时使用**：证明跨越多步归约、涉及多个耦合引理、准备进入 `research-loop` 多路拆解、或准备启动 `formalize` 写 Lean 4。
- **严禁事项**：
  - 严禁在定义和引理接口未对齐前直接堆砌长算式或 Lean tactic。
  - 严禁在蓝图里用「显然」「类似可得」「由标准理论可知」掩盖实质缺口。
  - 严禁在未核对原题面的情况下私自加强假设或削弱结论来让蓝图「看起来更顺」。

## 前置输入检查

动笔前先读原件（遵循 `principle-primary-source-only`）：

1. 原始问题陈述或目标定理稿件（逐字核对量词顺序、定义域、边界与退化情形）。
2. 仓库现有记号表、已证引理清单与 `Dead-End Ledger`（负信号台账，避免重走已被证伪的中间分解）。
3. 若主定理陈述本身仍有歧义，先停下收口定义与边界（对应 `math-mode` 的 `scope` 阶段），再画蓝图。

## 执行步骤

### 1. 锁定核心定义与主定理陈述

先写出「不可漂移锚点」：

- **记号与对象表**：列出每个数学符号的类型、定义域、边界约定与是否依赖隐含参数（如维数、特征、正则性、测度/拓扑约定）。
- **精确主定理（`T0`）**：完整写出全部显式假设、量词顺序与精确结论，并标注来源原件路径与行号。任何原题隐含但必需的常规约定，单列为「需确认假设」，不得悄悄混入。

### 2. 设计引理依赖图（Blueprint DAG）

将 `T0` 自顶向下拆解为颗粒度适中的微引理节点（每个节点应能由单个代理或单次短推导独立证明、证伪或验证）：

- **无环约束**：依赖关系必须是严格有向无环图（DAG），绝不允许循环论证。
- **接口严密**：上游节点的 `Outputs` 必须能逐字支撑下游节点的 `Inputs`；若两者间存在常数换算、边界补丁或范数等价，显式建一个胶水引理或标为未闭合义务。
- **每个节点固定记录 7 个字段**：
  1. `ID`（如 `D1` 定义、`L1` 引理、`C1` 计算证书节点、`T0` 主定理）
  2. `Statement`（精确数学陈述，禁止口号式概括）
  3. `Inputs`（前置假设与依赖节点 ID）
  4. `Outputs`（向下游提供的精确性质或界）
  5. `Status`（`PROVED` / `CANDIDATE` / `OPEN_OBLIGATION` / `EXTERNAL_DEP` / `BLOCKED`）
  6. `Evidence Tier`（当前所处 6 档证据阶梯：`猜想` / `数值` / `候选` / `已审` / `证书` / `Lean 内核`）
  7. `Verification Target`（计划验收方式：人工+`refute` 审稿 / `create-certificate-verifier` 重放 / `create-lean-verifier` 内核证明）

### 3. 标定关键路径与最高风险节点

不要把所有引理平均用力。明确标出：

- **关键路径（Critical Path）**：决定主定理生死的核心主干链条。
- **高风险瓶颈（Top 1-3 Risk Nodes）**：最可能存在反例、最依赖未证实估计、或历史上最容易在边界处翻车的节点。
- **外部依赖审查（`EXTERNAL_DEP`）**：凡引用文献定理处，必须写出文献原件的**精确适用条件**并逐条核对本蓝图是否全部满足；未核对原件的引用标为待核义务。

### 4. 植入前置证伪检查点（Falsification Checkpoints）

为每个高风险引理绑定一个低成本的 `falsify-first` 检查点，明确「先试着打穿它，再投入证明」：

- 给出具体测试对象（小 $N$ 枚举、边界退化点、精确有理/符号样例或随机极值搜索）。
- 写清**剪枝触发条件**：若该节点被反例击穿，整条蓝图是否需要局部替换接口，还是整条路线作废并写入 `Dead-End Ledger`。

### 5. 输出蓝图与验收自检

输出前做四项自检：

1. **无环性**：是否存在任何直接或间接循环依赖？
2. **闭环性**：假定所有叶子节点与 `EXTERNAL_DEP` 成立，能否严格拼出 `T0`，中间无隐形跳跃？
3. **保真度**：`T0` 与原题面是否 1:1 等价，未偷加假设或弱化结论？
4. **可执行性**：第一个高风险节点的 `falsify-first` 探针和第一个可证引理的下一步动作是否清晰到可直接派发？

## 输出格式

1. **锚点定义与主定理（`T0`）**：含原件引用与待确认边界。
2. **Blueprint DAG 视图**：用简洁依赖清单或 `mermaid` `flowchart TD` 展示节点依赖边。
3. **节点规格表**：逐节点列出 `ID / Statement / Inputs / Outputs / Status / Evidence Tier / Verification Target`。
4. **关键路径与风险排序**：标出 Top 风险节点及 `OPEN_OBLIGATION` / `EXTERNAL_DEP` 清单。
5. **前置证伪检查点**：每个风险节点对应的 `falsify-first` 探测方案与剪枝阈值。
6. **推荐推进顺序**：先验证哪几个高风险检查点，再按哪条拓扑序推进 `prove` / `research-loop` / `formalize`。
