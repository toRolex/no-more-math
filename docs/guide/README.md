# `math-mode` 使用指南

本指南面向首次使用 `no-more-math` 的数学研究者。日常研究不需要记住全部 22 个技能和 17 套操作流程：记住单一入口 `/math-mode` 即可；不确定选哪条路时问 `/math-help`；需要自定义各角色模型或启用跨家族对抗审稿时，再用 `/setup-math-mode` 配置数学工种模型路由。

完整术语见 [GLOSSARY.md](../../GLOSSARY.md)，架构设计理由见 [ADR 0001](../adr/0001-single-source-and-symlink-distribution.md)、[ADR 0002](../adr/0002-pstack-boundary-and-not-shipped-here.md) 与 [ADR 0003](../adr/0003-math-model-routing-and-four-verification-gates.md)。

## 1. 安装与校验

### 软链安装到工作区与课题子仓

在 `no-more-math` 根目录执行幂等软链安装脚本（先用 `--dry-run` 预演，确认无误再落盘）：

```bash
uv run python scripts/install_symlinks.py \
  --target /path/to/math/.agents/skills \
  --target /path/to/math/project-repo/.agents/skills \
  --backup-dir /tmp/math-mode-backup-$(date +%F) \
  --dry-run
```

去掉 `--dry-run` 即执行实际安装。脚本会为全部 22 个技能目录建立绝对路径软链，在替换旧副本前完整备份，并原样保留各课题仓既有的项目本地验证技能（如 `verify-*`）与研究草稿。

### 同步检查与套件校验

修改顶层代理提示词源（`agents/*.md`）后同步便携副本，或运行完整黑盒校验（含隔离软链安装自测与 负例报红校准）：

```bash
uv run python scripts/sync_resources.py --check
uv run python scripts/validate_suite.py
```

若要对本机已安装目录做只读软链验收，追加 `--check-install` 参数：

```bash
uv run python scripts/validate_suite.py \
  --check-install /path/to/math/.agents/skills
```

### 配置数学工种模型

安装完成后，如需自定义各角色模型、调整预算或启用跨家族审稿，在会话中输入 `/setup-math-mode`（Codex 里选 `$setup-math-mode`）。它会读取本机 `~/.agents/model-availability.md`（若存在），避开禁用模型并遵守推理强度上限，将配置写入当前客户端对应的数学模型规则文件；路径、回退与生效说明见 [README.md](../../README.md#改成你自己的)。

## 2. 常用提示词配方

调用 `/math-mode` 时，直接说明目标命题、所需交付、原始材料位置以及不可更改的条件；不需要手工指定 playbook 名称。

| 场景 | 可直接参考的提示词 | 命中的核心流程 |
|---|---|---|
| 锁死题面边界 | `/math-mode 先只核对 problems/01.md 的对象、量词和边界假设，列出所有隐含前提，不开始证明。` | `scope` |
| 跨语种查重与查文献 | `/math-mode 检索中、俄、英三语文献里关于该紧算子谱隙估计的已知定理和等价表述，逐条附原文出处。` | `literature-hunt` |
| 拆分证明蓝图 | `/math-mode 给主定理画一份 Tao 风格的引理依赖图（DAG），标出每个微引理的接口和首个最弱环节。` | `blueprint` |
| 单轮探索与反例先行 | `/math-mode 先用 falsify-first 在小维度和退化网格上测 30 分钟，看这个不等式是否存在反例。` | `explore` |
| 牛津式多路进化循环 | `/math-mode 对命题 05 启动多路并行探索，先排雷再并行攻关，每两轮做一次群体剪枝并更新 Dead-End Ledger，关键节点用 ketchup 给我拍板。` | `research-loop` |
| 解释已有结论 | `/math-mode 只解释 ROUTE.md 第 2 节的谱假设 S：它是否蕴含零点全在临界线上？不证明 S。` | `explain` |
| 严格证明或反驳 | `/math-mode 尝试证明引理 3.2；若某一步卡住，停在第一处未证义务并给出最小缺口。` | `prove` / `disprove` |
| 常数与上界爬山 | `/math-mode 固定输入与基线，把该误差界里的常数继续收紧，每次有效改进保留可复现脚本。` | `bound-hillclimb` |
| 独立对抗审查 | `/math-mode 对稿件 v3 跑跨家族 refute 与盲审 statement-auditor，严格区分证伪与论证未闭合。` | `audit-proof` |
| Lean 4 形式化验收 | `/math-mode 将引理 2.4 形式化到 formal/ 目录，完成全量 lake build、公理白名单审查与陈述盲审。` | `formalize` |
| 共享引理变动回退 | `/math-mode 引理 1.3 的假设收紧了，沿依赖图查清受影响下游定理并界定最小回退面。` | `lemma-blast-radius` |
| 接手 / 暂停 / 打包交付 | `/math-mode 打包当前成果，按 6 档证据阶梯逐项标定，附可复现命令与未覆盖范围。` | `resume` / `pause-safely` / `package-result` |
| 不确定选哪条路 | `/math-help 我有一份 20 页组合证明草稿和一个 Python 穷举脚本，应该先审哪一项？` | `/math-help` |

## 3. 牛津式进化探索循环（`research-loop`）

短证明或明确的单次检查直接走 `prove`、`disprove` 或 `explain` 即可。面对中长程开放数学问题时，`/math-mode` 会切入 `research-loop`，落地牛津大学数学系实践并叠入前置蓝图与四道硬验证门：

```mermaid
flowchart TD
    A["定界与查重 (scope + literature-hunt)"] --> B["拆解引理依赖图 (blueprint DAG)"]
    B --> C["Lead Agent 并行撒出多路探索 (swarm / arena)"]
    C --> D["每路先排雷 (falsify-first)"]
    D --> E["推演 / 反驳 / 爬山 + 半小时级数值或精确验算"]
    E --> F["定时群体会商剪枝"]
    F -->|淘汰路线| G["提炼边界反例与障碍 -> 写入 Dead-End Ledger"]
    G -->|负信号回馈全队| C
    F -->|幸存候选| H["人类周期拍板 (ketchup): 留 / 停 / 分裂衍生"]
    H -->|继续深化或分叉| C
    H -->|进入收尾验收| I["按目标证据档位运行所需验证门 (refute / statement-auditor / 证书重放 / Lean 内核)"]
    I -->|任一门打回或引理变更| J["最小回退面 (lemma-blast-radius)"]
    J --> C
    I -->|所需门通过| K["按 6 档 Claim Tier 打包可传授交付 (package-result)"]
```

这个闭环有四条核心纪律：

1. **坏点子不是沉没成本**：每条被剪枝的路线都必须把具体的边界反例、退化例子或结构障碍写入 `Dead-End Ledger`，让其他并行分支立即避开同一堵墙。
2. **探索轻量、验收从严**：探索分支用低成本小规模探测与半小时级脚本快速试错；收尾时按目标证据档位只跑所需验证门（`Candidate` 不跑审查，计算证书仅用于计算主张，Lean 仅在目标为 `Lean Kernel` 时启动）。
3. **人类只做高杠杆拍板**：主协调代理负责并行撒网、初筛与汇总，通过 `ketchup` 给出聚焦决策的简报，由研究者在周期节点拍板保留、终止或分叉路线。
4. **任何成果必须可传授**：最终交付通过 `package-result` 输出 6 档证据阶梯标定、精确复现命令、未覆盖边界与每步可追溯的人类可读证明链。

## 4. 下一步阅读

- 遇到歧义、异常报告、新数学输入、多路待审或共享引理变更时，按症状查阅 [实战分诊手册（field-guide.md）](./field-guide.md)。
- 想了解这套原则与验证门源自哪些真实踩坑，阅读 [真实协作轨迹（collaboration-traces.md）](./collaboration-traces.md)。
