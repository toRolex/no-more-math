no-more-math：设计来源与致谢
==========================

本套件的单入口、按需读取 playbook 和原则、子代理分工，以及验证器的
创建／维护分工，参考了 Lauren Tan 的 pstack。上游对照版本为 0.15.50：
https://github.com/cursor/plugins/tree/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack
上游许可：MIT，Copyright (c) 2026 Lauren Tan（见该版本 pstack/LICENSE）。
本机跨客户端适配以 fleet 的 pstack 镜像为对照，不把镜像专有的 Codex
隐式调用策略归为上游功能。

以下记录 2026-12-02 设计讨论中的来源，条目使用最终发布的名字。
“参考”说明设计从哪里来；“直接复用”表示执行时读取外部安装的原件。
二者都不表示相关作者认可本套件，或外部研究使用本仓完全相同的流程。

一、本仓功能技能：本仓名称 ← pstack 原型
--------------------------------------
- `math-mode` ← poteto-mode：单入口选流程，主会话负责执行。
- `math-help` ← poteto-help：选型向导，给可直接使用的提示词。
- `setup-math-mode` ← setup-pstack：按角色配置模型，另设数学工种表。
- `blueprint` ← architect：把接口设计改为定理、引理和依赖图； 数学侧参考 Terence Tao 的 Blueprint 实践与 LeanArchitect。
- `falsify-first` ← tdd：借“先见红”，先用小例和边界试图推翻命题； 设计讨论也参考了 Aletheia 和 Harmonic Aristotle。
- `refute` ← interrogate：把攻击代码 diff 改为攻击候选证明； 区分能证伪命题的反例与只说明证明未闭合的断点。
- `lemma-blast-radius` ← blast-radius：追踪引理变动后真正失去依据的下游。
- `create-certificate-verifier` ← create-verification-skill：从原始参数重放计算证书。
- `maintain-certificate-verifier` ← maintain-verification-skill：区分验算器漂移与结论失效。
- `create-lean-verifier` ← create-formal-verification-skill：为数学定理生成 Lean 内核、陈述与公理依赖的验收检查。
- `maintain-lean-verifier` ← maintain-formal-verification-skill：随原稿或 定义变更复查，防止代码能编译却已不再证明原题。

二、本仓数学原则：有明确原型的注明原型，无单一原型的不硬配
------------------------------------------------------
左侧省略统一前缀 principle-；右侧的 pstack 原则也省略此前缀。

- `statement-fidelity` ← 旧 math-mode 的题面保真经验；讨论参考 Tao / Aristotle。
- `falsify-before-proving` ← fix-root-causes 与 Aletheia / Aristotle；牛津工作流 补入将失败路线记录为排除依据的做法。
- `kernel-over-prose` ← prove-it-works 与形式化实践；本仓采用内核或精确算术验收。
- `blueprint-before-tactics` ← foundational-thinking、type-system-discipline 与 Tao Blueprint。
- `explicit-obligations` ← 最初考虑仿照 no-comments / comment-sicko 查禁词， 后否决；最终要求指出缺少哪一步证明，不以措辞判错。
- `primary-source-only` ← Erdős-81 与旧 math-mode：不能拿重建稿代替原件过审。
- `scope-matched-evidence` ← explain-the-number 与旧 math-mode：结论不超出证据覆盖范围。
- `falsifiable-verifier` ← test-behavior-not-implementation 与 create-formal-verification-skill 的正负例校准。
- `minimal-rollback` ← Crouzeix 课题的局部回退经验，不是另一个 blast-radius 技能。
- `tier-the-claim` ← 早期 AI_MATH_WORKFLOW.md，以及讨论引用的 Tao / OpenAI Math 实践；六档阶梯是本仓的交付约定。
- `teachable-proof` ← Kate Wenqi Zhu 在牛津介绍的工作流：证明应可解释、 可追溯、可传授；不是从 pstack 的 teach 技能翻写而来。

三、math-mode 内的 playbook 与子代理
---------------------------------
右侧列的是流程原型，不是隐式调用的同名技能。例如 blueprint 技能参考
architect，但 blueprint 流程参考 multi-phase-plan。

- `scope` ← 旧 math-mode 的题面定界。
- `literature-hunt` ← 数学研究的跨语种文献查重与定理假设核对，无单一 pstack 原型。
- `blueprint` ← pstack 的 multi-phase-plan 与 Tao Blueprint。
- `explore` ← 旧 explore 与 pstack 的 prototype。
- `research-loop` ← 牛津多路线探索：并行试探、会商剪枝、保留失败信息、人工选路。
- `explain` ← 旧 explain 与 pstack 的 investigation。
- `prove` ← 旧 prove、pstack 的 feature 与早期 AI_MATH_WORKFLOW.md。
- `disprove` ← pstack 的 bug-fix 与数学反例探测。
- `bound-hillclimb` ← pstack 的 hillclimb：同一基线下改进常数或界。
- `tighten-proof` ← pstack 的 refactoring；简化论证，不改变要证的命题。
- `audit-proof` ← 旧 audit、pstack 的 runtime-forensics / trace-forensics 与 interrogate 的对抗审查。
- `formalize` ← Tao Blueprint、Aristotle 与早期数学工作流中的 Lean 形式化。
- `resume` ← 旧 resume 与 pstack 的 session-pickup。
- `pause-safely` ← pstack 的 pause-safely 与早期数学工作流的交接记录。
- `autonomous-run` ← pstack 的 autonomous-run。
- `package-result` ← pstack 的 opening-a-pr / shipping 与数学成果的复现要求。
- `author-math-skill` ← pstack 的 authoring-a-skill / eval。

math-agent 参考 pstack 的 poteto-agent。statement-auditor 是独立评估后新增的
数学角色：只读原题与最终陈述，不读证明叙事。没有发布 proof-sicko 或
no-handwaving；也没有发布独立的 numerical-audit 技能。
分发验证借鉴了 pstack 的黑盒检查与资源同步 --check；按路径触发 CI
参考 cursor/plugins。数学交付规格见 https://github.com/toRolex/no-more-math/issues/1 。

四、Not shipped here：使用外部原件，不在本仓重新发布
-------------------------------------------------
pstack 功能技能（22）：
- 并行与编排：swarm、arena、figure-it-out
- 决策记录与简报：show-me-your-work、recall、ketchup、ketchup-video
- 问题澄清：in-your-own-words、sharpen、reframe
- 解释与教学：how、why、teach
- 写作与复盘：unslop、bro、technical-writing、reflect、correct
- 基准与控制流验证：benchmark-checklist、create-formal-verification-skill、
  maintain-formal-verification-skill、statechart

pstack 通用原则（8）：
  principle-attack-the-premise、principle-build-the-lever、
  principle-encode-lessons-in-structure、principle-exhaust-the-design-space、
  principle-guard-the-context-window、principle-never-block-on-the-human、
  principle-sequence-verifiable-units、principle-subtract-before-you-add

其他不随仓分发的配置、工具与资产：
- 用户的 ~/.agents/model-availability.md 与 ~/.agents/math-models.md。
- Lean 4、Lake、Mathlib；uv 管理的 Python 数学栈，如 SymPy、FLINT/Arb、
    NumPy/SciPy、mpmath；按任务选用的 Z3 等求解器。
- poteto-mode、interrogate、setup-pstack 的软件工程职责仍归 pstack；
    已有课题的项目级 TLA+ 验证器仍归各课题。这些不计入上述 22 + 8 项。

同一个上游技能可以有两种用途：本仓 Lean 验证器借鉴了 pstack 形式化
验证器的设计；验证软件控制流时，仍直接使用 pstack 的 TLA+ 原件。
typescript-best-practices、make-bot-ui、automate-me 是明确未纳入的方案，
不是 math-mode 运行所需的依赖。

五、数学实践来源
--------------
- Kate Wenqi Zhu（牛津大学数学研究所），AI for Mathematics: open problems,
  a workflow, and what it leaves behind：https://www.maths.ox.ac.uk/node/86369
- Google DeepMind，Towards Autonomous Mathematics Research（Aletheia）：
  https://arxiv.org/abs/2602.10177
- 项目内的实际经验：Erdős-81、Crouzeix、Goldbach、Erdős #561/#617/#149
  与三角网格谱体积法。每个案例暴露的问题与吸收位置见
  docs/guide/collaboration-traces.md；分发与软件工程边界见
  docs/adr/0002-pstack-boundary-and-not-shipped-here.md。
