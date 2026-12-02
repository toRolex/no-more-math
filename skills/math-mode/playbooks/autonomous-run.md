# 长程与过夜自主研究（Autonomous Run）

在研究者明确授权的长程或过夜窗口内，围绕可机检退出条件持续迭代推进，全程保留可审计的 TSV 决策轨迹、周期简报与硬性预算边界。

## 适用场景

- 研究者明确指令「过夜跑」「不要停」「跑完为止」或给出明确算力/轮次预算的长程证明、界值爬山、形式化清零 `sorry` 或多路进化探索。
- 必须在无人值守期间依然严守项目暂停阶段门、模型可用性上限与不可逆写入红线。

## 步骤

1. **先锁定可机检的退出条件与硬性预算。** 开跑前写清：（a）明确退出谓词（例如「目标定理 Lean 4 零 `sorry` 且通过公理与盲审门」「找到满足全部前提的反例并过重放验证器」「界值 `C < C_0` 且精确证书验证通过」）；（b）总轮次、子代理并发度与时间预算硬上限；（c）核实目标子仓 `AGENTS.md`，确认无未解禁的暂停阶段门。
2. **初始化决策审计台账与唤醒机制。**
   - 调用 `show-me-your-work` 建立 `decision.tsv`（记录每轮 `iter`、`branch/hypothesis`、`action`、`verifier_result`、`claim_tier`、`verdict`、`artifact_path`），并同步维护 Dead-End Ledger。
   - 依据当前运行环境选择唤醒或节奏机制：有原生 `/loop` 或调度工具时按合理检查间隔推进；无原生定时器时以固定轮次预算分批推进，绝不用裸 `sleep` 轮询空转。
3. **主循环按可验证小单元推进。** 每轮只做证据支持的最小增量（调用 [research-loop.md](research-loop.md)、[bound-hillclimb.md](bound-hillclimb.md) 或 [formalize.md](formalize.md) 的对应步骤），结束前必须运行真实校验门（脚本重放、`refute`、`statement-auditor` 或 `lake build`）：
   - 实质推进退出谓词且校验全绿的改动保留并记入 `decision.tsv`；
   - 未带来净增益或破坏验证门的改动整块丢弃，并把失败原因沉淀进 Dead-End Ledger。
   原则：`principle-sequence-verifiable-units`、`principle-never-block-on-the-human`、`principle-guard-the-context-window`。
4. **周期生成面向人类的 `ketchup` 简报。** 每隔约定轮次或出现关键阶段突破/路线转向时，落盘一份简短 `ketchup` 摘要（当前进展、Claim Tier 变化、新增 Dead-End 条目与剩余预算），方便研究者醒来或中途查看时秒懂全局。
5. **突破平台期与识别真实死胡同。** 连续数轮无进展时，先复盘共同前提（`principle-attack-the-premise`）、调用 `reframe` 换路线或改走 [literature-hunt.md](literature-hunt.md)；若确认遇到本质障碍或耗尽预算，严禁放宽退出谓词凑「胜利」，直接触发 [pause-safely.md](pause-safely.md) 干净停机。
6. **自主修复途中的工具与脚本缺陷，但严守不可逆红线。** 验证脚本报错、格式漂移或局部辅助工具缺陷直接在授权范围内自行修复并继续；遇到删除研究产物、`git push --force`、修改原题面或越权触碰暂停项目时，立即暂停等待研究者裁决。

## 验收出口

- 交付完整长程运行总结：初始退出谓词、实际运行轮次与预算消耗、保留与丢弃的改动清单、最终谓词与 Claim Tier 状态、`decision.tsv` 与 `ketchup` 简报路径、更新后的 Dead-End Ledger。
- 若达成目标，转入 [package-result.md](package-result.md) 正式打包；若未达成，按 [pause-safely.md](pause-safely.md) 留下冷启动可接手的检查点与第一处未证义务。
