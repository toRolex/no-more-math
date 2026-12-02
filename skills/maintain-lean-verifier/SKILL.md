---
name: maintain-lean-verifier
description: "在论文稿件、共享引理、Lean 证明或工具链变动后维护项目本地 Lean 4 验收技能（verify-lean-<target>/）。重审自然语言与形式化陈述等价性、重跑 lake build 与 #print axioms，严格区分证明/API 漂移与静默陈述弱化。用于 /maintain-lean-verifier。"
disable-model-invocation: true
---

# Maintain Lean Verifier

Lean 编译全绿只证明「代码满足当前 `.lean` 文件里的签名」，并不能防止某次修改悄悄弱化了签名、加了隐含假设或与演进后的论文定理脱节。

本技能是 `create-lean-verifier` 所建本地 `verify-lean-<target>/` 技能的同步维护循环，用于拦截代码与稿件之间的语义漂移、越权公理和未披露的 `native_decide` 扩展。

遵循原则：`principle-statement-fidelity`、`principle-kernel-over-prose`、`principle-falsifiable-verifier`、`principle-minimal-rollback`。

## 四种明确裁决结果（Outcomes）

每次维护结束必须给出唯一明确裁决：

- **`in-sync`**：自 `sync_commit` 起双侧均无实质漂移，完整 `lake build` 零 `sorry`、公理白名单、`decide`/`native_decide` 审计与陈述盲审全部通过。
- **`updated`**：因纯证明/Mathlib API 升级或经稿件证实的合法定理修订更新了验证技能，全部内核门禁与盲审重新通过，已推进 `sync_commit`。
- **`semantic-drift-or-broken`**：出现未授权的静默陈述弱化、假设偷换、新增 `sorry`/越权公理、未披露 `native_decide` 信任边界扩大或构建失败。这是**真实形式化缺陷，绝非工具漂移**。
- **`blocked`**：Lean toolchain/缓存不可用、依赖缺失或稿件与目标定理映射不明导致无法核验。写明精确阻塞原因。

## 编辑范围铁律

- **仅允许编辑 `verify-lean-<target>/` 自身文件与验收脚本**。
- **严禁**在维护过程中擅自修改论文定理陈述、弱化 Lean 目标定理签名、放宽公理白名单或默许未授权 `native_decide` 来凑通过。

## 执行步骤

### 1. 定位目标验证技能并读取基线

在项目技能目录（`.agents/skills/`、`.cursor/skills/`、`.claude/skills/` 或 `.pi/skills/`）中查找 `verify-lean-<target>/`：

- 多个候选且未指明时先问用户；不存在则停止并指向 `/create-lean-verifier`。
- 读取其中记录的：`sync_commit`、`lean-toolchain`、覆盖的论文稿件路径、Lean 文件清单、目标定理全限定名、公理白名单与 `decide`/`native_decide` 策略（若未记录 `sync_commit`，取该验证技能目录最近一次提交并明示）。

### 2. 双侧变更审计（稿件侧 + Lean 侧）

分别 diff 自 `sync_commit` 至当前状态的两侧变更，严禁只看 Lean 不看论文：

- **稿件侧（Prose）**：检查原题面、假设条件、定义、常数边界与主定理陈述是否变动。
- **Lean 侧（Formal）**：检查 `lean-toolchain`、`lakefile.*`、目标定理签名、被引用自定义定义/结构体、导入模块、证明体与 `decide`/`native_decide` 使用是否变动。

对每项变动做出清晰归类，**严格区分以下两类性质完全不同的变化**：

1. **证明/API 漂移（Proof / API Drift）**：目标定理签名与所有相关自定义定义的数学含义未变，仅发生 tactic 重构、Mathlib API 名称变更、工具链升级或模块路径重构。
2. **静默陈述弱化或语义漂移（Silent Statement Weakening）**：目标定理签名新增了原稿不存在的前提、缩小了量化范围、放宽了不等式/等式结论、把自定义谓词改得更弱或退化、或稿件已更新强结论而 Lean 仍停留在旧弱结论。

### 3. 重跑全套内核硬门禁

按验证技能执行全量内核核验（不跳过任何一项）：

1. **完整构建零 `sorry`**：运行目标模块及全部依赖的完整 `lake build`，确认退出码 `0` 且无 `sorry`、`admit` 或 `sorryAx`。
2. **公理白名单重查**：对全部目标定理重新运行 `#print axioms <FullTheoremName>`，比对显式白名单（`propext`、`Classical.choice`、`Quot.sound`），拦截任何新增自定义 `axiom`、`sorryAx` 或未批准公理。
3. **`decide` vs `native_decide` 信任边界重审**：核查是否新引入了 `native_decide`、`Lean.ofReduceBool` 或 `Lean.trustCompiler`；若原先纯内核验收被悄悄替换为 `native_decide`，直接判为信任边界退化并报红。

### 4. 重启上下文隔离的陈述保真盲审

- **强制触发条件**：凡稿件侧定理/定义发生改动，或 Lean 侧目标定理签名及任何影响陈述语义的**传递自定义定义**发生改动，**必须**启动独立只读子代理，载入随包便携副本 [statement-auditor](references/statement-auditor.md) 执行 Mode 2 最终验收盲审。
  - 只喂给盲审代理：更新后的自然语言定理原件 + 更新后的 Lean 最终签名与影响陈述语义的全部传递自定义定义源码 + 本次实测的 `lake build` 结果、`#print axioms` 输出与 `decide`/`native_decide` 使用位置（或明确确认未使用）的信任边界检查摘要。
  - 严禁附带证明体、Git commit 解释或作者辩护词。
- **豁免条件**：仅当稿件侧零改动，且已核实 Lean 目标定理签名及所有影响陈述语义的传递自定义定义均逐字零 diff（纯证明体/tactic 改动）时，方可记录「签名与传递定义零 diff」跳过重复盲审；无法确认传递定义零变化时一律重做盲审，且第 3 步的 `lake build`、`#print axioms` 与 `native_decide` 审计始终必跑。

### 5. 故障定性与下游回退联动

- 若发现静默陈述弱化、公理越权、未授权 `native_decide` 或构建失败，立即定性为 **`semantic-drift-or-broken`**，给出旧/新签名对照、盲审逐条异议或编译器原错输出，**严禁推进 `sync_commit`**。
- 若变更源自多个形式化定理共享的底层引理或定义，提示调用 `/lemma-blast-radius` 沿依赖图清点所有受波及的下游定理与稿件章节。

### 6. 同步更新验证技能与冷启动复验

仅当第 3、4 步全部通过后（裁决为 `in-sync` 或 `updated`）：

- 更新 `verify-lean-<target>/SKILL.md` 中的 `lean-toolchain`、覆盖文件列表、定理全限定名（如有重构或有据修订）与 `sync_commit`。
- 若验收脚本本身有调整，做一次负例校准确认其仍能拦截注入的 `sorry` 或越权公理，并清理临时篡改。
- 冷启动重跑一次更新后的验收命令确认无误。

## 输出报告

- **裁决结果**：`in-sync` / `updated` / `semantic-drift-or-broken` / `blocked`。
- **双侧 diff 摘要**：旧 `sync_commit` -> 当前状态，明确区分「证明/API 漂移」与「静默陈述弱化」。
- **内核硬门禁实测**：`lake build` 退出码与零 `sorry` 结果、各定理 `#print axioms` 输出与白名单比对结果、`decide` vs `native_decide` 审计结论。
- **陈述盲审结论**：盲审是否触发、1:1 等价性结果或发现的每一处语义偏差。
- **`sync_commit` 状态与后续建议**：是否已推进同步点；如失败，指出精确修复点或是否需要运行 `lemma-blast-radius`。
