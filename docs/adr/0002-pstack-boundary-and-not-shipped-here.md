# ADR 0002：与 pstack 的职责边界及 Not shipped here 策略

- 状态：Accepted
- 日期：2026-12-03

## 背景

当前工作环境中已经全局安装了 `pstack` 技能集（包含通用多代理并行调度、反思纠偏、写作润色、上下文重建、性能基线检查以及面向软件状态机的 TLA+ 形式化验证技能）。如果在 `no-more-math` 中把这些通用能力重新实现或复制一份，会导致两类问题：

1. **命名冲突与加载歧义**：与本地 `fleet` 全局技能清单重名，造成 harness 路由不可预测。
2. **重复造轮子与维护分裂**：通用写作、并行调度和代码级形式化验证属于跨领域基础设施，在本仓维护私有 fork 只会迅速落后于上游。

## 决策

1. **只交付数学原生资产**：`no-more-math` 仅交付 11 个数学原生功能技能、11 条数学原生原则与 2 个数学子代理提示词源。只有 `math-mode` 与 `setup-math-mode` 保留隐式调用；其余 20 个技能在 frontmatter 与 Codex 策略中均关闭隐式调用，由用户显式选择或由已选流程直接读取正文。除入口、向导与配置技能（`math-mode`、`math-help`、`setup-math-mode`）外，其余技能使用直觉语义短名（如 `blueprint`、`falsify-first`、`refute`、`lemma-blast-radius`），避免无意义的 `math-` 前缀刷屏，并通过 `validate_suite.py` 自动校验与本地 `fleet` 全局技能零重名冲突。
2. **显式声明 `Not shipped here` 复用边界**：在 `math-mode` 路由中明确接线直接复用的 22 个全局 `pstack` 功能技能与 8 条全局 `pstack` 通用原则，在根目录 `NOTICE.md` 中维护逐项来源清单，并在 `README.md` 的「不随本仓分发」章节概览复用边界与缺项行为，绝不将其复制或 fork 进本仓。
3. **验证体系与工程体系各司其职**：
   - 通用软件工程任务继续使用 `pstack` 的 `poteto-mode`、`interrogate` 与 `setup-pstack`，本仓不替代它们。
   - 面向脚本、工作流或分布式协议控制流的 TLA+ 形式化验证继续由 `pstack` 的 `create-formal-verification-skill`、`maintain-formal-verification-skill` 与 `statechart` 负责；各数学子仓中既有的项目本地 TLA+ 验证技能保持原样不动。
   - 面向数学对象本身的计算证据独立重放与 Lean 4 定理内核验收，由本仓的 `create-certificate-verifier`、`maintain-certificate-verifier`、`create-lean-verifier`、`maintain-lean-verifier` 承担。

## 后果

- **正面**：仓库职责清晰、体积精干，数学工作流可以零成本享受全局 `pstack` 在并行（`swarm`、`arena`）、决策摘要（`ketchup`、`show-me-your-work`）、沟通写作（`unslop`、`bro`、`technical-writing`）与元反思（`reflect`、`correct`）上的成熟能力。
- **约束**：完整运行 `math-mode` 的跨技能分支需要目标环境已安装对应全局 `pstack` 技能；若某些外部技能缺失，对应 playbook 需明确降级路径或报告缺项，不得静默伪造执行。
