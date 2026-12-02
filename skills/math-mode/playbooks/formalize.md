# Lean 4 形式化与内核验收（Formalize）

把已锁定题面的定理与引理蓝图落地为 Lean 4 代码，以盲审题面等价、完整构建零 `sorry` 与公理白名单审查完成 `Lean 内核` 级验收。

## 适用场景

- 候选证明或已审证明需要升级到最高档 `Lean 内核` 级别。
- 现有 Lean 4 工程中残留 `sorry`、存在自然语言稿件与形式化声明漂移，或尚未建立项目级自动化验收门禁。

## 步骤

1. **先写形式化声明并立即做签名预审（防「零 `sorry` 错题」）。** 按原题面写出 Lean 4 目标定理签名与核心定义后，**在动笔写证明 tactic 之前**，先启动隔离上下文的 [../references/statement-auditor.md](../references/statement-auditor.md)（首行读 [../worker.md](../worker.md)，按 `statement auditor` 槽位路由，显式指定 **Mode 1 签名预审**），只输入原始数学题面与 Lean 定义/定理声明，逐项比对类型、隐式参数、量词范围与退化情形。若预审发现弱化或偷换，先修声明再写证明。原则：`principle-statement-fidelity`。
2. **蓝图映射到 Lean 模块，逐个消灭 `sorry`。** 对照 [blueprint.md](blueprint.md) 的引理 DAG 建立对应 Lean 引理骨架，按依赖顺序逐个消除 `sorry`。复杂分支可派发 `math-agent`（载入 [../references/math-agent.md](../references/math-agent.md)，按 `proof, blueprint, formalize` 槽位路由）在隔离文件或子模块并行攻克独立引理。原则：`principle-blueprint-before-tactics`、`principle-sequence-verifiable-units`。
3. **接入项目本地 Lean 验证器。** 首次形式化调用 `create-lean-verifier`，已有工程变更后调用 `maintain-lean-verifier`，统一执行四项硬检查：
   - **完整构建零 `sorry`**：在项目根执行完整 `lake build`，确认目标文件及全部传递依赖均无 `sorry`、`admit` 或逃逸占位。
   - **公理白名单核查**：对每个目标主定理运行 `#print axioms <TheoremName>`，确认仅使用标准允许公理（如 `propext`、`Classical.choice`、`Quot.sound`），零自定义 `axiom` 或 `Lean.ofReduceBool` 偷渡。
   - **`decide` 与 `native_decide` 信任边界标注**：严格区分内核归约的 `decide` 与依赖编译器/外部求值器的 `native_decide`。凡出现 `native_decide` 或 `Lean.ofReduceBool`，必须显式标注信任边界降级，不得静默混标纯内核证明。
   - **最终陈述复盲审**：全部 `sorry` 清零后，将最终合并版本的目标定理声明连同 `lake build` 与 `#print axioms` 输出再次交给 [../references/statement-auditor.md](../references/statement-auditor.md) 执行 **Mode 2 最终验收盲审**，防范形式化中途悄悄改坏签名。
   原则：`principle-kernel-over-prose`、`principle-falsifiable-verifier`。
4. **同步自然语言稿件与提交记录。** 若形式化过程中发现自然语言证明需补边界假设或修改引理，调用 `lemma-blast-radius` 追踪论文与代码双向同步，并记录本次通过验收的精确提交哈希与 Lean / Mathlib 工具链版本。

## 验收出口

- 交付完整验收证据：目标定理 Lean 路径与签名、完整 `lake build` 退出码 0 且零 `sorry` 的输出、`#print axioms` 完整清单、`decide` vs `native_decide` 核查结果、`statement-auditor` 终审通过记录、以及精确提交哈希与工具链版本。
- 全部通过且无 `native_decide` 信任缺口时，方可授予 `Lean 内核` Claim Tier；若仍有局部 `sorry` 或信任边界例外，如实降档并列出精确剩余义务。
