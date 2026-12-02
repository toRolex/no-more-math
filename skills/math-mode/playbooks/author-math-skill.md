# 编写与维护数学技能（Author Math Skill）

在唯一真源仓库 `no-more-math` 中新增、修改或精简技能、原则、Playbook 或代理提示词，并确保资源同步、包边界与单一黑盒校验全绿。

## 适用场景

- 实战中暴露出重复发生的漏检、新数学研究范式或已有技能/Playbook 的摩擦点，准备沉淀回 `no-more-math`（可先配合 `reflect` 与 `correct` 复盘）。
- 需要新增或修订 `skills/` 下的功能技能、原则叶子技能、`skills/math-mode/playbooks/` 流程或 `agents/` 提示词源。

## 步骤

1. **先检验是否真的需要新增技能（零重复、零冲突）。**
   - 核查是否已由本仓现有技能或 22 个全局 `pstack` 复用技能（Not shipped here）覆盖；能通过加强现有 Playbook 或验证器负例解决的，不新造冗余技能。原则：`principle-subtract-before-you-add`、`principle-encode-lessons-in-structure`。
   - 若确需新增技能名，确认不与全局 `fleet` / `pstack` 预设重名，且遵循语义短名约定（仅入口、向导与配置带 `math-` 标识）。
2. **遵守标准包边界与元数据契约。**
   - 每个技能目录包含合法 YAML frontmatter（`name` 与目录名完全一致、非空 `description`）；所有原则叶子技能必须声明 `disable-model-invocation: true`。
   - 技能包内所有 Markdown 相对链接必须严格留在**各自技能包目录以内**，严禁写越界相对路径指向 `../../docs/`、`../../agents/` 或其他同级技能目录；引用其他技能或原则一律使用反引号精确技能名。
   - 模型路由相关文档必须严格服从 `~/.agents/model-availability.md`，严禁在任何默认或回退模板中写入禁用模型系列。
3. **只编辑唯一真源，随后运行资源同步。**
   - 代理提示词一律只改仓库顶层 `agents/math-agent.md` 与 `agents/statement-auditor.md`，绝不手改 `skills/*/references/` 下的生成副本。
   - 修改完成后运行 `uv run python scripts/sync_resources.py`，把顶层代理提示词无漂移同步到各技能包的便携副本。
4. **同步路由、术语表与文档，再跑黑盒校验。**
   - 若增删 Playbook、功能技能、原则或全局复用清单，同步更新 `skills/math-mode/SKILL.md`、根 `README.md`、`GLOSSARY.md`（若引入新术语）以及 `scripts/validate_suite.py` 中的契约清单。
   - 运行完整黑盒校验：`uv run python scripts/validate_suite.py`（含 `sync_resources.py --check`、元数据、包边界、路由一致性、禁止模型守卫、隔离临时目录安装测试与 5 项负例报红校准）。原则：`principle-falsifiable-verifier`。
5. **用 `unslop` 复核文字并按需更新本机软链。** 清除冗余套话与模糊表述；若新增了顶层技能目录且需要同步到工作区软链，在获得授权后通过 `scripts/install_symlinks.py` 完成幂等更新并做只读验收。

## 验收出口

- `uv run python scripts/sync_resources.py --check` 退出码 0，便携副本零漂移。
- `uv run python scripts/validate_suite.py` 退出码 0（包含全部静态契约、隔离安装测试及全部负例校准通过）。
- 清楚汇报变更了哪些技能/Playbook/代理源、解决的具体实战问题、以及校验命令的真实输出。
