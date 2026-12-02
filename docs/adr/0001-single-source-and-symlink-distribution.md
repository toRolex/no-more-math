# ADR 0001：唯一真源仓库与绝对软链分发

- 状态：Accepted
- 日期：2026-12-03

## 背景

此前 `math-mode` 以散落副本的形式同时存在于数学总工作区及多个数学课题子仓（如 `goldbach`、`justin-sun-prize-research`、`triangular-spectral-volume`），并伴随老旧的仓内校验脚本。这带来三个结构性问题：

1. **多副本漂移**：在某个子仓改进的工作流、分诊规则或审查约束无法同步到其他课题仓，很快演化成互不兼容的分支版本。
2. **污染课题仓历史**：技能文档修改混入数学论文、推导与实验数据的 Git 提交历史与检查流程。
3. **跨 harness 能力差异**：不同 Agent 运行时（Claude Code、Codex、Pi、Antigravity、Gemini 等）的技能发现路径不同，且多数标准 Agent Skills 安装不会自动注册具名子代理。

## 决策

1. **唯一真源（Single Source of Truth）**：将 `no-more-math` 确立为 `math-mode` 数学研究技能套件的唯一维护源，集中管理全部 22 个标准 Agent Skill（11 个功能技能与 11 条数学原则叶子技能）以及 2 个顶层子代理提示词源（`agents/math-agent.md`、`agents/statement-auditor.md`）。
2. **技能包自包含边界**：每个 `skills/<name>/` 目录都是独立合规的 Agent Skill，内部所有相对 Markdown 链接不得越出各自技能目录边界，确保无论整仓软链还是单技能复制分发均不出现断链。
3. **便携提示词自动同步**：子代理提示词只在根目录 `agents/` 下维护一份；由 `scripts/sync_resources.py` 剥离代理注册 frontmatter 并追加生成头，同步至消费技能包内的 `references/` 目录（当前同步至 `skills/math-mode/references/` 与 `skills/create-lean-verifier/references/`）。无具名子代理支持的 harness 直接把便携副本交给通用子代理；CI 通过 `scripts/sync_resources.py --check` 强制零漂移。
4. **幂等绝对软链安装与安全迁移**：通过 `scripts/install_symlinks.py` 将全部 22 个技能目录以绝对路径软链安装到数学总工作区（覆盖各 Agent 运行时目录）及各数学课题子仓。任何被替换的旧副本或遗留检查脚本在删除前均完整备份至带日期的临时目录；安装器严格保留各课题仓既有的项目本地技能（如 `verify-*`）与研究草稿，不修改任何数学论文、实验数据或 Lean 源码。
5. **单一高层黑盒校验接缝**：由 `scripts/validate_suite.py` 在本地与 GitHub Actions CI 中统一验证包结构、frontmatter、跨包零冲突、副本零漂移、链接边界、路由与文档一致性、隔离临时目录软链安装以及 12 项负例报红校准。

## 后果

- **正面**：技能升级一处提交即可在所有已软链工作区即时生效；课题子仓保持纯粹的科研历史；单技能独立分发与跨 harness 移植不依赖私有注册机制。
- **约束**：编辑 `agents/*.md` 后必须运行 `uv run python scripts/sync_resources.py` 更新便携副本；任何技能内文档不得写跨出本技能目录的相对链接（跨技能引用统一按技能名描述，由宿主技能目录解析）。
