# 证明推进（Prove）

交付新证明：短证明直接推演核对，长证明先走引理蓝图 DAG 并按引理逐个验收，最终送入四道硬验证门。

## 适用场景

- 命题已基本定界，需要为原题或具体引理给出严格证明。
- 短证明可直接一次性闭环；多步骤长证明需要系统拆解、逐引理验收与独立审查。

## 步骤

1. **锁死原题并先做快速排雷。** 核对原题面、假设、量词及目标 Claim Tier（未定先走 [scope.md](scope.md)）。除非已有明确短证，否则先用 `falsify-first` 检查边界与退化情形，防止对假命题空耗算力。原则：`principle-statement-fidelity`、`principle-falsify-before-proving`。
2. **分流短证明与长证明。**
   - **短证明直通车**：1 至 3 步可完整闭环且不引入共享引理时，直接写出完整推导，每步标明所用假设与外部定理，核对无隐含边界条件后直接进入第 5 步。
   - **长证明先建蓝图**：涉及多层规约或辅助构造时，先运行 [blueprint.md](blueprint.md)（调用 `blueprint`）构建引理 DAG；若需要多条竞争路线并行试探，改走 [research-loop.md](research-loop.md)。原则：`principle-blueprint-before-tactics`。
3. **逐引理闭环推进。** 按 DAG 依赖顺序（先攻高风险瓶颈引理），一次只做透一个引理单元并立即自检。每完成一个引理，明确列出其已证依赖、剩余未证义务与任何新增条件；若借用计算步骤，优先写出精确算术可重放脚本（`uv run`）。原则：`principle-sequence-verifiable-units`、`principle-explicit-obligations`、`principle-kernel-over-prose`。
4. **局部碰壁或引理改口时的处置。**
   - 某个引理只能靠额外假设推出时，立即标为「条件版」并核查下游是否能消化该假设，绝不静默改弱原题。
   - 若修改了共享引理接口或发现上游错误，调用 `lemma-blast-radius` 只回退受影响下游分支。原则：`principle-minimal-rollback`。
   - 同一前提连败两轮时，停下来检验前提本身或尝试 [disprove.md](disprove.md)。原则：`principle-attack-the-premise`。
5. **送入四道硬验证门。** 候选证明闭环后（此刻仅为 `候选` 档），按目标级别进入 [audit-proof.md](audit-proof.md)（`refute` 跨家族对抗审稿 + [../references/statement-auditor.md](../references/statement-auditor.md) 盲审 + 计算证书重放）及 [formalize.md](formalize.md)（Lean 4 内核验收）。
6. **若预算先到。** 按 [pause-safely.md](pause-safely.md) 交付已验证的独立引理、第一处未证步骤与精确剩余证明义务，不虚报完成。

## 验收出口

- 逐项核对假设、量词与推导链，显式标注精确 Claim Tier（未过独立审稿最高只标 `候选`，绝不标 `已审` / `证书` / `Lean 内核`）。
- 若存在任何额外假设、未证引理或未重放外部计算，全部在首屏清单中显式列出。
- 涉及原题结题时，先核对目标子仓 `AGENTS.md` 与题面入口，确认所有前提与量词完全覆盖，未获对应验收不关闭原题。
