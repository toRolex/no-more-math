---
name: create-lean-verifier
description: "生成项目本地 Lean 4 形式化验收技能（verify-lean-<target>/）。锁定 toolchain、commit 与目标定理名，强制完整 lake build 零 sorry、#print axioms 公理白名单、decide vs native_decide 信任边界审计，并调用随包 statement-auditor 执行上下文隔离陈述盲审。用于 /create-lean-verifier。"
disable-model-invocation: true
---

# Create Lean Verifier

为包含 Lean 4 形式化代码的数学课题生成一个项目本地验收技能（`<skills>/verify-lean-<target>/`），让后续冷启动 Agent 能以统一硬门禁验证「代码真的通过 Lean 内核、未偷带私货公理、未静默扩大运行时信任边界、且形式化签名与自然语言定理 1:1 等价」。

遵循原则：`principle-kernel-over-prose`、`principle-statement-fidelity`、`principle-falsifiable-verifier`、`principle-tier-the-claim`。

> 边界说明：本技能专用于 **Lean 4 数学定理形式化验收**。计算证书重放用 `create-certificate-verifier`；软件代码与脚本控制流的 TLA+ 协议验证用全局 `pstack` 的 `create-formal-verification-skill`。

## 六道硬验收门禁（缺一不可）

1. **环境与目标精确锁定**：写死 `lean-toolchain` 版本、当前 Git commit、`lakefile.lean` / `lakefile.toml` 配置、目标模块名，以及所有被验收目标定理的**全限定 Lean 名称**（例如 `MyProject.MainTheorem.bound_holds`）。
2. **完整 `lake build` 且严格零 `sorry`**：必须对目标模块及全部传递依赖执行完整 `lake build`，确认退出码为 `0`，且目标模块与依赖树中零 `sorry`、零 `admit`、零隐式 `sorryAx` 告警。
3. **公理白名单核查（`#print axioms`）**：对每一个目标定理运行 `#print axioms <FullTheoremName>`，逐项比对显式公理白名单：
   - **默认白名单**：仅允许 Lean 标准基础公理 `propext`、`Classical.choice`、`Quot.sound`（以及不依赖任何公理的纯项）。
   - **硬拦截红线**：出现 `sorryAx`、任意自定义 `axiom`、或未获显式记录批准的外部公理时，一律判定失败报红。
4. **`decide` vs `native_decide` 信任边界审计**：
   - 明确区分走 Lean 内核规约的 `decide`（信任边界保持在 Lean 内核内）与依赖编译器及本机运行时求值的 `native_decide`（会引入 `Lean.ofReduceBool` / `Lean.trustCompiler`）。
   - 必须同时通过 `#print axioms` 输出与源码扫描核查目标定理及依赖链中是否使用了 `native_decide` 或引入 `Lean.ofReduceBool` / `Lean.trustCompiler`。
   - 若存在 `native_decide`，**严禁**冒充纯内核验收通过：要么替换回内核可验的 `decide`/显式证明，要么经用户明确授权后单列标注为「扩展信任边界（含 `native_decide` / `Lean.ofReduceBool`）」并限制结论措辞。
5. **上下文隔离的定理陈述盲审**：调用随包规范 [statement-auditor](references/statement-auditor.md) 启动独立只读子代理执行 **Mode 2 最终验收盲审**。
   - **严格信息隔离**：只向盲审子代理提供（a）自然语言原题面或论文定理原件；（b）目标 Lean 定理最终签名及其影响陈述语义的全部传递自定义定义/结构体源码；（c）`lake build` 构建结果、`#print axioms` 实测输出，以及 `decide`/`native_decide` 使用位置（或明确确认未使用）的信任边界检查摘要。**严禁提供**证明体（tactics）、作者注释解释、聊天上下文或「为什么这样写等价」的辩护叙事。
   - **拦截重点**：零 `sorry` 但偷加隐含假设、缩小域、弱化量词/不等式、把核心谓词定义成平凡真值或空集合。
6. **同步基线记录（`sync_commit`）**：在生成的 `SKILL.md` 中记录覆盖的自然语言稿件路径、Lean 文件路径与当前通过全部门禁的 `sync_commit`。

## 执行步骤

### 1. 盘点 Lean 工程与对应稿件原件

读取仓库文件并确认：

- `lean-toolchain`、`lakefile.lean` 或 `lakefile.toml`、以及当前 `git rev-parse HEAD`。
- 目标定理全限定名列表、所在 `.lean` 文件路径、以及对应的自然语言原题面/论文稿件路径与定理编号。
- 确定项目技能目录 `<skills>`（沿用仓库已有技能目录，默认 `.agents/skills/`）。
- 若仓库当前连基础 `lake build` 都无法通过，先如实报告编译现状与失败点，不假造绿灯技能。

### 2. 建立只读自动化验收检查脚本

在 `<skills>/verify-lean-<target>/scripts/` 下建立可重复运行的只读检查脚本（不污染主 Lean 库源码）：

1. 运行针对目标模块的完整 `lake build`。
2. 通过临时驱动文件或 `lake env lean` 对全部目标定理执行 `#print axioms <FullTheoremName>`，解析输出并校验每条公理均在显式白名单 `{propext, Classical.choice, Quot.sound}` 内。
3. 显式区分并报告 `decide` 与 `native_decide`：扫描目标及其本地依赖模块中的 `native_decide` 用法，并在 `#print axioms` 中独立检测 `Lean.ofReduceBool` 与 `Lean.trustCompiler`。
4. 任何门禁失败（非零构建退出码、出现 `sorryAx`、越权公理、未授权 `native_decide`）均打印明确故障项并以非零码退出（严禁依赖会被 `-O` 剥离的 `assert`）。

### 3. 生成 `<skills>/verify-lean-<target>/SKILL.md`

编写带合法 YAML frontmatter（`name: verify-lean-<target>` 与精准 `description`）的技能文件，不得留占位符，须包含：

- **锁定元数据**：`lean-toolchain` 版本、目标定理全限定名、覆盖稿件路径与 Lean 文件清单、`sync_commit`。
- **公理白名单与 `decide`/`native_decide` 策略**：显式列出允许公理集合及 `native_decide` 信任边界处理规则。
- **一键内核验收命令**：完整 `lake build` + 零 `sorry` + `#print axioms` + `native_decide` 审计命令及预期输出。
- **陈述盲审操作规程**：明确规定如何按 `statement-auditor` Mode 2 规范做上下文隔离盲审（喂入原题面、最终 Lean 签名及传递定义、`lake build` 结果、`#print axioms` 输出与信任边界摘要，严格隔离证明体）。
- **负例校准说明**：如何通过临时注入 `sorry` 或未授权公理验证检查脚本必红。

### 4. 交付前端到端实跑与负例校准（未实跑只是草稿）

1. **正例实跑**：按生成的 `SKILL.md` 完整运行 `lake build`、`#print axioms` 核查、`decide`/`native_decide` 审计，并真实调用一次 [statement-auditor](references/statement-auditor.md) 完成上下文隔离陈述盲审。
2. **负例校准**：在隔离临时副本或可立即回滚的临时检查驱动中注入一个 `sorry` 或自定义 `axiom`（以及如有需要测试未授权 `native_decide`），确认验收脚本确实报红返回非零码，随后彻底清除临时变更并确认工作树干净。

若正例实跑暴露真实的 Lean 编译错误、越权公理或盲审语义漂移，如实报告，**严禁**弱化定理签名或白名单来凑通过。

### 5. 交付与维护引导

汇报已锁定的目标定理、toolchain、`lake build` 与 `#print axioms` 实测结果、`decide`/`native_decide` 审计结论、盲审结论与 `sync_commit`；提示后续稿件、引理或 Lean 代码演进时使用 `/maintain-lean-verifier` 同步对齐。
