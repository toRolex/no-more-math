# no-more-math

`math-mode` 数学研究 Agent 技能套件的唯一真源仓库，参照 [`pstack`](https://github.com/toRolex/pstack) 的插件化结构与轻量化 CI 校验范式构建。适用于 Claude Code、Codex、Pi、Antigravity、Gemini 等多 harness 环境，不强绑定特定 IDE 的私有注册机制。

核心设计：**极简单一入口**（日常只记 `/math-mode`）+ **牛津式多路进化探索循环**（并行试错、群体剪枝、负信号沉淀至 `Dead-End Ledger`、人类周期拍板）+ **四道独立硬验证门**（跨家族对抗证伪、隔离上下文陈述盲审、计算证书独立重放、Lean 4 内核验收）+ **6 档证据阶梯**（`猜想 -> 数值 -> 候选 -> 已审 -> 证书 -> Lean 内核`）。

- 领域术语表：[GLOSSARY.md](./GLOSSARY.md)
- 架构决策记录：[ADR 0001 唯一真源与软链分发](./docs/adr/0001-single-source-and-symlink-distribution.md) · [ADR 0002 pstack 边界与 Not shipped here](./docs/adr/0002-pstack-boundary-and-not-shipped-here.md) · [ADR 0003 数学工种模型路由与四道硬验证门](./docs/adr/0003-math-model-routing-and-four-verification-gates.md)
- 文档与实战：[使用指南](./docs/guide/README.md) · [实战分诊手册](./docs/guide/field-guide.md) · [真实协作轨迹](./docs/guide/collaboration-traces.md)

## 快速开始

### 1. 绝对软链安装到工作区与课题子仓

使用幂等安装脚本将全部 22 个技能（11 个功能技能 + 11 条数学原则）软链到目标技能目录。替换旧副本前会先完整备份，且绝不触碰各课题仓既有的研究草稿与项目本地 `verify-*` 技能：

```bash
uv run python scripts/install_symlinks.py \
  --target /path/to/math/.agents/skills \
  --target /path/to/math/your-project/.agents/skills \
  --backup-dir /tmp/math-mode-backup-$(date +%F)
```

可先附加 `--dry-run` 预演变更。

### 2. 三步上手

1. 运行 [`/setup-math-mode`](./skills/setup-math-mode/SKILL.md)：读取本机 `~/.agents/model-availability.md`，按数学工种（证明创意、数值仿真、对抗审稿、陈述盲审、文献挖掘、并行探索、综合判断）生成独立配置 `~/.agents/math-models.md`。
2. 发起任何数学研究任务时，直接调用 [`/math-mode`](./skills/math-mode/SKILL.md)：它会自动匹配 17 套操作流程中的合适分支、加载对应数学原则并接线外部 `pstack` 技能。
3. 不确定该走哪条路线、或需要可直接粘贴的提示词配方时，调用 [`/math-help`](./skills/math-help/SKILL.md)。

```text
/math-mode 先对 problems/01.md 做 scope 定界和 literature-hunt 查重，再给出 Tao 风格的 blueprint 引理依赖图。
```

```text
/math-mode 对这份候选证明和计算证书跑 audit-proof：启动跨家族 refute、statement-auditor 盲审以及原始参数重放校验。
```

## 功能技能（11 个）

除入口、向导与模型配置带 `math-` 标识外，其余功能技能均采用直觉语义短名，与本地 `fleet` 全局技能清单零冲突。

| 技能 | 定位与适用场景 |
|---|---|
| [`math-mode`](./skills/math-mode/SKILL.md) | 唯一日常主入口；内置 17 套操作流程路由、全部数学原则与复用原则索引、`pstack` 触发器接线及自主推进纪律。 |
| [`math-help`](./skills/math-help/SKILL.md) | 选型向导、路线咨询与可直接粘贴的提示词配方；只答疑与给配方，不擅自启动重任务。 |
| [`setup-math-mode`](./skills/setup-math-mode/SKILL.md) | 检测可用模型并维护用户级数学工种配置 `~/.agents/math-models.md`；严格遵守禁用名单与推理强度上限，不覆写受管软链。 |
| [`blueprint`](./skills/blueprint/SKILL.md) | 构建 Tao 风格证明蓝图与引理依赖图（Blueprint DAG），将单体大定理拆解为逐个可验收的微引理。 |
| [`falsify-first`](./skills/falsify-first/SKILL.md) | 反例先行探测；通过小规模枚举、边界/退化情形与符号/SMT 搜索低成本排雷，淘汰伪猜想。 |
| [`refute`](./skills/refute/SKILL.md) | 跨模型家族对抗证伪审稿；只采信附带反例或精确逻辑断点的实质异议，显式区分「证伪」与「论证未闭合」。 |
| [`lemma-blast-radius`](./skills/lemma-blast-radius/SKILL.md) | 共享引理、假设或证书接口变更后的下游影响面追踪与最小回退面（Minimal Rollback）界定。 |
| [`create-certificate-verifier`](./skills/create-certificate-verifier/SKILL.md) | 生成项目本地计算证书重放验证技能；强制原始参数独立重建、区分无本地工件的外部引用，并做正例与「格式合法但数学错」负例校准。 |
| [`maintain-certificate-verifier`](./skills/maintain-certificate-verifier/SKILL.md) | 在主张或计算脚本变动后维护项目本地计算证书验证器，准确区分验证器漂移与数学结论失效。 |
| [`create-lean-verifier`](./skills/create-lean-verifier/SKILL.md) | 生成项目本地 Lean 4 验收技能；执行全量构建零 `sorry`、公理白名单审查、`decide` 与 `native_decide` 信任边界标注、陈述盲审与提交绑定。 |
| [`maintain-lean-verifier`](./skills/maintain-lean-verifier/SKILL.md) | 在论文稿件、引理或 Lean 工程演进后同步维护本地 Lean 验证技能，防范自然语言与形式化声明之间的语义漂移。 |

## 操作流程（17 套 Playbooks）

所有操作流程均由 [`math-mode`](./skills/math-mode/SKILL.md) 按本轮交付目标自动路由；项目级四套验证器技能由主入口、`audit-proof`、`formalize` 与 `setup-math-mode` 直接拉起。

| 分组 | 操作流程 | 适用场景 |
|---|---|---|
| 定界、文献与探索 | [`scope`](./skills/math-mode/playbooks/scope.md) | 锁死原始题面、对象、量词、边界条件与隐含假设，防范跑偏。 |
| 定界、文献与探索 | [`literature-hunt`](./skills/math-mode/playbooks/literature-hunt.md) | 跨语种（中俄英等）与冷门历史文献挖掘，核对已知定理条件与等价表述。 |
| 定界、文献与探索 | [`blueprint`](./skills/math-mode/playbooks/blueprint.md) | 拆解定理证明蓝图与引理依赖图，识别首个关键缺口。 |
| 定界、文献与探索 | [`explore`](./skills/math-mode/playbooks/explore.md) | 轻量化单路探索、小规模算例试探与猜想机制发掘。 |
| 定界、文献与探索 | [`research-loop`](./skills/math-mode/playbooks/research-loop.md) | 牛津式多路进化探索总循环：并行探索、半小时级验算、群体会商剪枝、写入 Dead-End Ledger、人类周期拍板与幸存分叉。 |
| 定界、文献与探索 | [`explain`](./skills/math-mode/playbooks/explain.md) | 只读解释已有定理、假设、适用范围或局部证明逻辑，不擅自展开新证明。 |
| 证明、证伪与优化 | [`prove`](./skills/math-mode/playbooks/prove.md) | 构造完整证明或推进指定引理节点，精确交付首处未证义务。 |
| 证明、证伪与优化 | [`disprove`](./skills/math-mode/playbooks/disprove.md) | 构造合法反例并独立验证其同时满足全部题设与违背目标结论。 |
| 证明、证伪与优化 | [`bound-hillclimb`](./skills/math-mode/playbooks/bound-hillclimb.md) | 锁定输入与基线，持续收紧不等式常数、误差界或有效阈值。 |
| 证明、证伪与优化 | [`tighten-proof`](./skills/math-mode/playbooks/tighten-proof.md) | 简化冗长论证、削弱多余假设、消除不必要的辅助构造并提升可读性。 |
| 核验与形式化 | [`audit-proof`](./skills/math-mode/playbooks/audit-proof.md) | 对固定版本原件执行跨家族 `refute`、`statement-auditor` 盲审与证书重放核验。 |
| 核验与形式化 | [`formalize`](./skills/math-mode/playbooks/formalize.md) | 将证明或局部引理形式化至 Lean 4，并通过完整构建、公理白名单与盲审验收。 |
| 长程、接手与交付 | [`resume`](./skills/math-mode/playbooks/resume.md) | 接手先前研究进度、吸收新数学输入或沿既有首个缺口无损续作。 |
| 长程、接手与交付 | [`pause-safely`](./skills/math-mode/playbooks/pause-safely.md) | 安全暂停在途研究，固定版本、未决义务、Dead-End Ledger 与交接入口。 |
| 长程、接手与交付 | [`autonomous-run`](./skills/math-mode/playbooks/autonomous-run.md) | 在明确授权与预算下长程自主推进研究循环，保留可审计的决策轨迹。 |
| 长程、接手与交付 | [`package-result`](./skills/math-mode/playbooks/package-result.md) | 按 6 档证据阶梯标定最终结论，附完整复现命令、未覆盖边界与可传授证明链。 |
| 长程、接手与交付 | [`author-math-skill`](./skills/math-mode/playbooks/author-math-skill.md) | 编写或修订数学技能与 playbook，并过全套黑盒校验与负例校准。 |

## 数学原则（11 条）

全部 11 条数学原生原则均作为独立只读叶子技能分发，且统一设置 `disable-model-invocation: true`（不自动触发），由 `math-mode` 原则索引与各技能在需要时按名引用。

| 原则技能 | 核心规则 |
|---|---|
| [`principle-statement-fidelity`](./skills/principle-statement-fidelity/SKILL.md) | 题面保真与防语义漂移：对象、量词、假设与结论 1:1 等价，额外前提必须标为条件版。 |
| [`principle-falsify-before-proving`](./skills/principle-falsify-before-proving/SKILL.md) | 反例先行与坏点子前置排雷：投入大证明前先测小规模、边界与退化情形，淘汰路线写入 Dead-End Ledger。 |
| [`principle-kernel-over-prose`](./skills/principle-kernel-over-prose/SKILL.md) | 形式化内核与精确算术高于自然语言自信：优先精确有理/符号/区间算术与 Lean 内核检查。 |
| [`principle-blueprint-before-tactics`](./skills/principle-blueprint-before-tactics/SKILL.md) | 蓝图与引理 DAG 先于算式与 tactic：先定依赖接口与关键引理，再进入细节推导。 |
| [`principle-explicit-obligations`](./skills/principle-explicit-obligations/SKILL.md) | 显式标出缺失证明义务：直接核查推理缺口而非机械查禁词，禁止用空话掩盖跳步。 |
| [`principle-primary-source-only`](./skills/principle-primary-source-only/SKILL.md) | 只审原件：绑定固定版本原式与源码，不拿摘要、口头复述或重建稿替原稿过审。 |
| [`principle-scope-matched-evidence`](./skills/principle-scope-matched-evidence/SKILL.md) | 证据覆盖范围必须与主张范围严格一致：有限样本、局部 Lean 构建或未重放外部计算不得冒充全称证明。 |
| [`principle-falsifiable-verifier`](./skills/principle-falsifiable-verifier/SKILL.md) | 校验器必须可证伪：每次建校必须同时验证真实正例通过与「格式合法但数学错误」负例必红。 |
| [`principle-minimal-rollback`](./skills/principle-minimal-rollback/SKILL.md) | 精准回退：沿引理依赖图追清受污染下游，只撤回受影响分支并保留独立成立的结论。 |
| [`principle-tier-the-claim`](./skills/principle-tier-the-claim/SKILL.md) | 结论按 6 档证据阶梯（猜想 -> 数值 -> 候选 -> 已审 -> 证书 -> Lean 内核）严格分级，正确性与文献新颖性分别标注。 |
| [`principle-teachable-proof`](./skills/principle-teachable-proof/SKILL.md) | 每步可解释、可追溯、可传授：拒绝无法复现的黑盒堆砌，让人类研究者能读懂并独立复核。 |

## 子代理提示词源（2 个）

仓库根目录维护 2 个规范子代理提示词源：

- [`agents/math-agent.md`](./agents/math-agent.md)：通用数学执行子代理，承担推导、反例探测、精确计算脚本与 Lean 4 形式化任务。
- [`agents/statement-auditor.md`](./agents/statement-auditor.md)：严格隔离上下文的只读定理陈述盲审代理，严禁读取证明叙事，只对照原题面与最终定理或 Lean 签名检验 1:1 等价、公理白名单与 `decide` / `native_decide` 信任边界。

标准 Agent Skills 安装不会自动注册具名子代理。因此本仓通过 [`scripts/sync_resources.py`](./scripts/sync_resources.py) 自动剥离代理注册 frontmatter，将上述提示词同步为随包便携副本：

- `skills/math-mode/references/math-agent.md`
- `skills/math-mode/references/statement-auditor.md`
- `skills/create-lean-verifier/references/statement-auditor.md`
- `skills/maintain-lean-verifier/references/statement-auditor.md`

不支持具名子代理的 harness 会直接读取这些随包副本并委派给通用子代理执行；编辑 `agents/*.md` 后运行 `uv run python scripts/sync_resources.py` 即可同步。

## 不随本仓分发（Not shipped here，与 pstack 配合使用）

为避免重复造轮子与技能命名冲突，`no-more-math` 不复制、不 fork 以下全局技能、原则与外部环境；`math-mode` 通过名称直接接线复用它们（设计理由见 [ADR 0002](./docs/adr/0002-pstack-boundary-and-not-shipped-here.md)）。

### 复用的 22 个全局 `pstack` 功能技能

| 分组 | 技能名 | 在数学研究中的协作角色 |
|---|---|---|
| 多路并行与编排 | `swarm`、`arena`、`figure-it-out` | `research-loop` 多路并行探索、多路线并排竞速、无内置流程时设计可审计流程 |
| 记忆、简报与决策轨迹 | `show-me-your-work`、`recall`、`ketchup`、`ketchup-video` | 可提交决策日志、跨会话上下文重建、人类周期拍板简报 |
| 问题澄清与术语对齐 | `in-your-own-words`、`sharpen`、`reframe` | 开题前复述确认理解、加深提示词、借专业术语重写需求 |
| 理解与教学 | `how`、`why`、`teach` | 理解现有计算/形式化代码、追溯历史设计动机、生成可传授讲解 |
| 写作、去套话与复盘 | `unslop`、`bro`、`technical-writing`、`reflect`、`correct` | 清理 AI 腔、白话转述、规范技术文档与论文说明、会话复盘与纠偏 |
| 基准与软件控制流形式化 | `benchmark-checklist`、`create-formal-verification-skill`、`maintain-formal-verification-skill`、`statechart` | 数值性能测量核查；脚本与工作流控制流的 TLA+ 形式化验证（不替代本仓数学证书与 Lean 4 验收） |

### 复用的 8 条全局 `pstack` 通用原则

- `principle-attack-the-premise`：两次以上基于同一前提修补仍失败时，质疑前提本身。
- `principle-build-the-lever`：非简单验证与批量检查一律构造可重跑脚本或工具。
- `principle-encode-lessons-in-structure`：把踩坑教训编码进校验器、元数据与脚本，而非堆砌文字提醒。
- `principle-exhaust-the-design-space`：重大路线分歧先做多条竞争原型并排比较。
- `principle-guard-the-context-window`：大量阅读与枚举下沉给子代理，主线程保持精干摘要。
- `principle-never-block-on-the-human`：可逆探索先执行并展示结果，只在不可逆或战略节点请人拍板。
- `principle-sequence-verifiable-units`：拆成逐个可验收的小引理与单元，验完一个再推下一个。
- `principle-subtract-before-you-add`：先删多余假设、死代码与冗余校验，再在更简基础上推进。

### 外部工具链、本机配置与纯软件工程技能

- **模型策略与路由配置**：`~/.agents/model-availability.md`（本机模型可用性禁用名单与推理强度上限）与 `~/.agents/math-models.md`（由 `setup-math-mode` 维护的用户级数学工种配置）。
- **形式化与计算工具链**：Lean 4 / Lake / Mathlib 工具链，以及由 `uv` 管理的 Python 精确算术与符号求解栈（SymPy、FLINT / Arb、NumPy/SciPy、mpmath 等）。
- **软件工程 `pstack` 技能**：`poteto-mode`、`interrogate`、`setup-pstack` 继续负责通用软件工程与代码评审，本仓不替代它们；各数学课题子仓既有项目本地 TLA+ 验证技能保持原样不动。

## 校验与 CI

所有维护脚本统一使用 Python 标准库并通过 `uv run` 执行，零第三方运行时依赖：

```bash
# 检查顶层代理提示词源与技能内便携副本是否零漂移
uv run python scripts/sync_resources.py --check

# 运行单一高层黑盒校验接缝（结构、链接边界、路由与文档一致性、禁用模型拦截、
# 隔离临时目录软链安装自测以及 12 项负例报红校准）
uv run python scripts/validate_suite.py
```

修改 `agents/*.md` 后运行 `uv run python scripts/sync_resources.py` 重新生成便携副本。仓库配置的轻量 GitHub Actions CI 会在推送和 PR 触及技能、代理、文档或脚本时自动执行 `--check` 与完整 `validate_suite.py`。
