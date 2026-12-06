import io
p = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/FINAL_AUDIT_REPORT.md"
t = io.open(p, encoding="utf-8").read()
seal = """
---

## 五、封版记录（2026-12-07）

本轮完成的任务驱动审计与封版修订：

| 项 | 内容 | 状态 |
|---|---|---|
| 标题升级 | Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks | 已同步至 PAPER.md、COVER_LETTER.md、README.md |
| 任务最优可达性 | 新增正式定义、可达窗口、不可达缺口 | 已写入 Methods 与 Results |
| 精确上包络 | 任务审计改用 rankinversion.py 的精确赢家轨迹，替代 1001 点扫描 | 8 个队列×任务组合结论一致 |
| 表述修正 1 | Harmony 在脑注释任务中为倒数第二（scVI 最低），非垫底 | 已修正 |
| 表述修正 2 | T2 标注为传导式评估，明确不宣称对未知供体泛化 | 已修正 |
| 表述修正 3 | T3 表述为「未观察到明显性能差异」，非「方法等效」 | 已修正 |
| 查新 | 与 SMAA rank acceptability、robust ordinal regression 建立关系；4 条 MCDA 文献经 Crossref 核实 | 已写入并附 DOI |

**查新结论**：在本次检索范围内，未发现针对单细胞整合排行榜的等价表述；但该概念在多准则决策分析中已有对应形式（SMAA 秩可接受度为零即任何权重下均不能排名第一）。**本论文不主张该概念的首创性**，仅主张其在单细胞整合基准上的应用与实证。检索未覆盖 benchmark validity 文献的系统综述，故不作优先权主张。

**实验运行数**：180 次整合运行（未新增）；另 20 次为取回 embedding 的同设计同种子重算（3 队列×5 方法 + 脑队列×5 方法）。

**最终决策维持 CONDITIONAL GO**，待办仅剩三项期刊政策人工核验与作者信息填写。
"""
t = t.rstrip() + "\n" + seal
io.open(p, "w", encoding="utf-8").write(t)
print("seal section added")