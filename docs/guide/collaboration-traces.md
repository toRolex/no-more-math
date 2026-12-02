# 真实协作轨迹与经验映射（Collaboration Traces）

`no-more-math` 的 11 条数学原则、17 套操作流程与四道硬验证门并非凭空设计，而是直接从以下 5 次真实数学研究协作的踩坑与复盘中提炼出来的结构化约束。

| 真实课题 / 轨迹 | 暴露的核心风险 | 沉淀到的 `no-more-math` 机制 |
|---|---|---|
| Erdős-81 | 拿转述摘要或重建稿代替原件过审，混淆转发者、作者与审阅者身份 | `principle-primary-source-only`、`audit-proof` |
| Crouzeix | 局部引理失效引发恐慌式全盘重做或静默改题 | `principle-minimal-rollback`、`lemma-blast-radius` |
| Goldbach（谱假设 S 路线） | 外部大规模算力结果未重放却易被混写成已证前提；经典 RH 与狄利克雷 GRH 范围错位 | `principle-scope-matched-evidence`、`principle-tier-the-claim`、`create-certificate-verifier` |
| Erdős #561（及 #617 / #149） | 候选搜索与独立检验耦合、把超时/校准/哈希当解题、混淆受限域覆盖与原题全解及新颖性 | `falsify-first`、`refute`、`principle-scope-matched-evidence`、`principle-tier-the-claim` |
| 三角网格谱体积法（Triangular SV） | 浮点启发与精确证书混写、局部 Lean 验收被夸大为全定理、缺少数学错误负例校准 | `principle-kernel-over-prose`、`principle-falsifiable-verifier`、`create-certificate-verifier`、`create-lean-verifier`、`statement-auditor` |

---

## 1. Erdős-81：只审原件与出处分离

**协作教训**：在跨多轮、多方转手的研究讨论中，一份候选论证常在转述、摘要或重新排版的过程中悄悄补上了原稿并不存在的前提，或者把审阅者临时提出的修补步骤混写成「原稿已通过验证」。同一段对话导出成两份文件后，还容易被误判为「两个独立来源互相印证」。

**制度化结果**：
- 形成 `principle-primary-source-only`：任何审查必须绑定固定版本的原始公式或源码，绝不拿摘要、口头复述或重建稿替原稿背书。
- 回复与审稿报告强制分开标注三类主体：谁送来材料、材料原始出处何在、本次由谁对哪一步作出判断；审查者另补前提后所得的推导一律按新候选回流，不记作原稿通过。

## 2. Crouzeix：最小回退面而非全盘推倒

**协作教训**：处理带多层引理依赖的分析猜想时，若某个共享边界估计或中间引理在对抗核查中出现漏洞，粗放的处理方式往往走向两个极端：要么为了硬接下游而静默加强原题假设，要么因为局部断点把所有相互独立的中间成果一并作废重来。

**制度化结果**：
- 形成 `principle-minimal-rollback` 与专用技能 `lemma-blast-radius`。
- 共享引理一旦失效或变更接口，先沿 `Blueprint DAG` 查清实际引用该步骤的下游节点，只撤回或降档受污染分支，保留不依赖出错步骤或另有完整独立证明的结论；受影响的旧审查记录不跨版本继承。

## 3. Goldbach：外部计算标注与证明范围对齐

**协作教训**：在 `goldbach/ROUTE.md` 梳理「狄利克雷 GRH + 谱假设 S 推出大偶数哥德巴赫猜想」的条件证明路线时，出现了三类极易混写的范围边界：
1. 经典 RH 的 Lean 形式化联合声明只覆盖经典 RH，不能用来替全模数狄利克雷 `GRH(N)` 背书；
2. 公开记录中仍在运行的额外导出重放不能提前计作通过，本仓仅核对源码声明与公开日志，并未本地重跑证明或形式化其到论文假设的衔接；
3. Oliveira e Silva 等人验证至 $4 \times 10^{18}$ 的有限区间结果在本仓没有本地可重放工件，且尚未获取出版社全文审读算法细节，因此既不能当作本仓重放证书，也不能在缺乏有效门槛 $N_0$ 之前宣称与渐近段无缝衔接。

**制度化结果**：
- 强化 `principle-scope-matched-evidence` 与 `principle-tier-the-claim`：外部大规模计算若无本地可重放工件，必须显式标注「引用外部结果，未重放」，绝不计入本仓 `证书` 档。
- 形式化前提与目标论文假设之间的衔接本身必须单列为显式证明义务（`principle-explicit-obligations`）。

## 4. Erdős #561（Justin Sun Prize 档案）：搜索与验证分离、贡献诚实标界

**协作教训**：在 `justin-sun-prize-research` 围绕 Erdős #561、#617 与 #149 的长程攻关中，几条硬经验反复起作用：
1. 候选构造搜索必须与最终检验彻底解耦：不能靠搜索评分器自己宣告找到反例，也不能从仅含成功样例的目录反推方法成功率；求解超时、环境校准成功或归档 SHA256 校验通过，都不等于解决了数学问题。
2. 多轮局部推进（如 E561 的 R57、R58、R60、R61）虽然通过了项目内独立 AI 符号审查并闭合了特定参数域或精确类，但完整原题仍为 `UNSOLVED`；仅由旧接受接口直接组合得出的结果（如 R59/R60）新增原题数学贡献如实记为 `0`。
3. 正确性接受与全局文献原创性严格区分：在完成外部专家评审与系统 prior-art 审计前，全局新颖性一律保持 `UNKNOWN`。

**制度化结果**：
- 在 `falsify-first`、`refute` 与 `field-guide.md` 中固化「搜索与独立检查解耦」「只成功目录不可估成功率」「严格区分受限域闭合与原题全解」。
- 在 `package-result` 与 `GLOSSARY.md` 中把「证据 6 档分级（正确性）」与「文献新颖性（默认 `UNKNOWN`）」列为两个正交字段。

## 5. 三角网格谱体积法（Triangular Spectral Volume）：精确有理证书、局部 Lean 边界与负例校准

**协作教训**：在 `triangular-spectral-volume` 中同时维护 SymPy/FLINT 精确算术证书、高精度数值实验、局部 Lean 4 形式化模块以及项目本地验证技能，沉淀了四条工程化数学验证铁律：
1. **严格区分启发数值与严密证书**：`mpmath` 高精度计算仅作探索，不替代严格区间证据；严密计算证书依赖 SymPy 有理算术与 FLINT / Arb 球算术，并从原始参数重新构造矩阵与特征多项式。
2. **局部 Lean 模块不可夸大为全定理**：`SlowSourceObstruction.lean` 与 `RadauFaceObstruction.lean` 虽在 `lake build` 中零 `sorry` 通过，但它们只形式化了特定参考元与低阶族上的局部障碍，不等于完整 PDE 收敛或超收敛误差定理；同时必须如实打印标准逻辑公理 `[propext, Classical.choice, Quot.sound]`，不把「零 `sorry`」说成「零公理」。
3. **验证器自身必须可证伪**：如果校验器只在正常输入上跑绿，它可能是空壳；必须用「格式合法但数学上错误」的负例验证它确实报红。
4. **验证对象分层**：脚本控制流的状态机校验归 `pstack` 的 TLA+ 技能族，数学证书重放与 Lean 4 验收归 `no-more-math` 的项目级验证技能，互不越界、也不误伤既有项目本地 `verify-*` 技能。

**制度化结果**：
- 催生 `principle-kernel-over-prose`、`principle-falsifiable-verifier`、`statement-auditor` 盲审代理，以及 `create-certificate-verifier` / `maintain-certificate-verifier` / `create-lean-verifier` / `maintain-lean-verifier` 四套项目级验证技能。
