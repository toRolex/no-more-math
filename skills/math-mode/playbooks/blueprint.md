# 证明蓝图与引理依赖图（Blueprint）

把复杂证明在动笔写细节算式或 Lean tactic 之前，拆解为 Tao 风格的引理依赖图（DAG）与明确接口，先打通结构瓶颈。

## 适用场景

- 定理无法用一两段短证直接推出，涉及多层规约、辅助构造或共享引理。
- 准备进入 [prove.md](prove.md)、[research-loop.md](research-loop.md) 或 [formalize.md](formalize.md)，需要先把全局结构拆成逐个可验收的小单元。
- 现有长证明结构混乱、依赖环绕或修改一处牵动全局，需要重梳依赖图。

## 步骤

1. **先锁定终局命题。** 核对原题的精确声明（若尚未锁定，先走 [scope.md](scope.md)），确保蓝图根节点与原题假设和量词 1:1 对齐。原则：`principle-statement-fidelity`。
2. **调用 `blueprint` 技能构建引理 DAG。** 按自顶向下倒推：主定理 -> 关键规约引理 -> 核心构造/估计瓶颈 -> 底层工具引理。对每个节点写清：
   - 唯一节点 ID（如 `L1`、`L2.1`）与简短标题；
   - 精确输入假设与输出结论（接口契约）；
   - 上游依赖边与下游被依赖节点；
   - 当前状态（`未证` / `数值支持` / `已有候选` / `已审` / `已有证书` / `Lean 已过`）与对应 Claim Tier。
3. **标出最高风险的红区节点。** 识别最可能翻车或最耗算力的 1 至 2 个核心瓶颈引理，优先为其安排 [disprove.md](disprove.md) / `falsify-first` 排雷，不要先把边角引理全写完才发现主瓶颈是假的。原则：`principle-blueprint-before-tactics`、`principle-falsify-before-proving`。
4. **检查无环性与隐含证明义务。** 验证依赖图无循环依赖；显式列出接口之间所有尚未衔接的边界条件、退化情形与外部定理依赖，禁止用「显然」「类似可得」掩盖接口缺口。原则：`principle-explicit-obligations`。
5. **切分可独立验证的推进顺序。** 将 DAG 排成逐个可验收的推进序列；标明哪些独立分支可安全并行（写入路径互斥），哪些必须串行验收。原则：`principle-sequence-verifiable-units`。

## 验收出口

- 产出一份完整、无环的引理依赖图（DAG）与节点接口表，根节点与原题完全等价。
- 每个未证节点都标明了当前 Claim Tier、已知风险点与第一步验证动作（优先对最高风险引理先证伪）。
- 蓝图可直接交给 [prove.md](prove.md)、[research-loop.md](research-loop.md) 或 [formalize.md](formalize.md) 执行，且后续任一共享引理变动时可供 `lemma-blast-radius` 直接溯源。
