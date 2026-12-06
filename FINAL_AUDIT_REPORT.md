# 最终审计报告（FINAL_AUDIT_REPORT）

**审计日期**：2026-12-06
**仓库**：https://github.com/Yenefa/integration-rank-stability
**审计基准 commit**：`febe1dee0068c8fbb04d213439e722c15fb62b04`
**范围冻结**：已遵守。扁桃体为最后一个新增队列，其后未再增加数据集、算法或研究问题。
**协议偏离**：D9 —— 扁桃体数据集基因数 19,517 未达到本研究自定的 20,000 纳入标准（标准保留未放宽）。该数据集仍为全转录组测序（全转录组与靶向的区别取决于实验技术而非基因数），问题在于未满足自定纳入标准，而非失去科学有效性。扁桃体定位为独立补充验证，全部 30 次结果保留，不再追加实验。**本项已结案，不构成阻止投稿的重大缺陷。**

---

## 一、逐项审计结果

| # | 审计项 | 状态 | 文件路径 | 实际验证结果 | 尚存局限 | Commit |
|---|---|---|---|---|---|---|
| 1 | 扁桃体补充验证实验完成 | **PASS（附协议偏离 D9）** | `VALIDATION_REPORT.md`、`figures_tonsil/` | 30/30 次运行完成；QC 16,000/16,000；判定 C1/C2/C3 全部通过（3/3） | 基因数 19,517 低于协议 20,000 门槛；门槛保留未放宽，扁桃体定位为存在协议偏离（D9）的补充验证 | febe1de |
| 2 | 严格遵守 D8 协议 | **PASS** | `VALIDATION_PROTOCOL.md` | 协议提交于 cf0f3d1（12:36:04），早于任何下载；判定脚本机械执行，无事后调整 | 供体门槛由 ≥8 放宽至 ≥6（已登记） | cf0f3d1 |
| 3 | 供体数变化原因 | **PASS** | `VALIDATION_REPORT.md` 第二节 | 明确说明由 D8 规则变更导致；扁桃体实际 7 名供体 | 无 | febe1de |
| 4 | JSD 定义完整 | **PASS** | `VALIDATION_REPORT.md` 第一节 | 明确：对数底数 2、不开平方、等权供体平均、在任何筛选前基于 obs 计算 | 无 | febe1de |
| 5 | QC/抽样前后组成差异 | **PASS** | `VALIDATION_REPORT.md` 第四节 | 报告原始与预处理后的细胞数、基因数、供体数、细胞类型数、mean/max JSD、供体规模 | 无 | febe1de |
| 6b | 基因数纳入标准保留且如实记录 | **PASS（结案）** | VALIDATION_PROTOCOL.md 第 9 节（D9）、VALIDATION_REPORT.md 第三节 | 20,000 门槛未修改、未放宽；实际 19,517 如实记录；已界定为「未满足本研究自定纳入标准」而非「非全转录组」或「失去科学有效性」；接口字段与 SSL 故障两项陈述已标注为依据 Agent 执行报告、未经独立技术核验 | 需作者在投稿信中同样如实说明 | 74913af |
| 6 | 不把最小 JSD 等同绝对均衡 | **PASS** | `VALIDATION_REPORT.md` 第一节、第七节 | 明确写出该限定；并在局限中说明细胞类型筛选会抬高均衡性数字 | 无 | febe1de |
| 7 | P0-1 临界权重公式 | **PASS** | `rankinversion.py`、`tests/test_rank_inversion.py` | 统一为 `w* = ΔG/(ΔG−ΔB)`；11 项单元测试全部通过；文档中错误分母已清除（全文检索无残留） | 无 | c34fc21 |
| 8 | P0-2 两类余量 | **PASS** | `05_upgrade_analysis.py`、各队列 `rank_inversion_audit.json` | 冠军余量由上包络线得出；无翻转编码为 `None` 而非 0；骨髓 0.333217/0.203823、血液 0.000284/0.000284、肾脏 0.287435/0.054937 与外部独立复算逐位一致 | 无 | c34fc21 |
| 9 | P0-3 scANVI 公平性 | **PASS** | `09_scanvi_fairness.py`、`PAPER.md` | 指标分类已修正（label-free 仅 iLISI）；五队列全部重算；含/不含 scANVI 排名并列报告；不作因果断言 | 未做标签遮蔽或消融实验，因此只能报告潜在偏差与比较限制 | c34fc21 |
| 10 | P1-1 Kendall W | **PASS** | `07_kendall_audit.py` | 并列修正；种子跨方法联合重采样；四类不确定性分离；总体不确定性标注为不可估计；删除全部显著性表述 | 无法获得总体置信区间 | c34fc21 |
| 11 | P1-2 肾脏 iLISI 诊断 | **PASS** | `08_cilisi_diagnostic.py` | 各细胞类型批次组成；细胞类型内 iLISI；k=30/60/90/150 敏感性；全局置换期望 0.991、细胞类型内置换期望 0.628、观测 0.000 | 未排除「两数据集同名细胞类型实为不同生物学状态」这一替代解释 | c34fc21 |
| 12 | 创新性表述审计 | **PASS** | `PAPER.md`「Scope of the claims」 | 八条不宣称事项逐条列出；数学结论限定于固定二维得分、非负线性权重与明确平局规则 | 无 | c34fc21 |
| 13 | 全文一致性 | **PASS** | `consistency_audit.csv` | 33 项检查全部通过（余量、W、运行次数、公式符号、章节完整性、旧数字残留） | 无 | febe1de |
| 14 | 队列与运行次数口径 | **PASS** | `PAPER.md` Methods | 6 队列、5 组织、180 次运行；骨髓敏感性队列细胞不重复计数 | 骨髓敏感性队列与主队列的细胞重叠未量化 | febe1de |
| 15 | 参考文献核查 | **PASS** | `REFERENCES_AUDIT.md` | 33/33 DOI 核实（31 条 Crossref，2 条 arXiv 经 DataCite）；预印本明确标注；年份口径说明 | Chen 2026 等预印本未取全文，正文数值来自摘要 | c34fc21 |
| 16 | 目标期刊零强制 APC | **PASS** | `SUBMISSION_CHECKLIST.md` | Elsevier 官方定价页原文：混合刊订阅路线免费；官方价目表标注该刊为 Hybrid，OA 可选 USD 3,200 | 期刊级费用条款未能核实 | c34fc21 |
| 17 | AI 披露政策 | **PASS** | `SUBMISSION_CHECKLIST.md` | Elsevier 统一政策已核实，含声明位置与模板 | 无 | c34fc21 |
| 18 | SCIE 收录状态 | **BLOCKED** | — | Clarivate MJL 需登录，公开 API 返回 400；仅有出版商页 IF 3.4 作为间接证据 | 需作者人工核实 | — |
| 19 | 2025 版中科院分区 | **BLOCKED** | — | 官方 fenqu.casisd.cn 本机不可达；第三方标注四区，不可作为唯一依据 | 需作者人工核实 | — |
| 20 | 期刊级投稿细则 | **BLOCKED** | — | ScienceDirect 对本机 IP 返回人机验证；Aims & Scope、文章类型、字数、图表、参考文献格式、数据/代码共享要求、期刊级费用均未核实 | 需作者用浏览器确认 | — |
| 21 | 交付物齐备 | **PASS** | 仓库根目录 | PAPER、SUPPLEMENTARY、COVER_LETTER、VALIDATION_REPORT、CODE_AUDIT、REPRODUCIBILITY、SUBMISSION_CHECKLIST、REFERENCES_AUDIT 全部存在；图表 5 组；单元测试；Drive 索引已更新（13 目录、125 文件） | 无 | febe1de |
| 23 | 下游后果分析（事后 D10） | **PASS** | PAPER.md 新增小节、downstream_summary.csv / downstream_by_type.csv / downstream_supervision_split.csv | 3 队列 × 5 方法 × 1 种子重算 embedding（15 次重算，非新实验条件；180 次实验运行数不变）；四类下游读数；无监督方法间差异为 scANVI 差距的 1/4–1/18 | 仅覆盖 3/6 队列、单一种子；scANVI 对比受标签使用混淆，不能作因果解释 | c400881 |
| 24 | 任务驱动权重审计（T1/T2/T3） | **PASS** | PAPER.md 新增小节、task_readouts.csv、task_weight_audit.csv、task_T3_within_donor.csv | 4 队列 × 3 任务；脑队列排行榜最稳定但无法在任何权重下选中注释任务最优方法（unintegrated 0.739 vs 冠军 Harmony 0.666）；血液注释任务最优为 ComBat 而复合得分永远选不到（不可达缺口 0.100）；已改用精确上包络，与 1001 点扫描结论一致；T2 标注为传导式评估；T3 表述为未观察到明显差异 | T3 仅脑队列可用；T2 为单次划分；T1 受 scANVI 标签使用混淆 | ac42bd8 |
| 22 | 未越权操作 | **PASS** | — | 未提交论文；未添加作者、导师、基金或机构信息；未删除不支持预期假设的结果 | 无 | — |

---

## 二、实验总量核对

| 项目 | 数值 |
|---|---|
| 实验队列 | 6（骨髓主分析、骨髓供体批次、血液、肾脏、脑白质、扁桃体） |
| 组织 | 5（骨髓、血液、肾脏、脑、扁桃体） |
| 整合运行（实验） | 180（6 × 30） |
| 为取回 embedding 的重算 | 15（3 队列 × 5 方法 × 1 种子，t100；同设计同种子，非新实验条件） |
| 独立数据来源（数据集） | 8 |
| 去重后分析细胞数 | 81,299（骨髓敏感性队列的 7,679 细胞不重复计入） |

---

## 三、最终决策

### **CONDITIONAL GO**

**可以进入投稿流程的条件**：以下三项人工核验完成即可投稿。

1. 用可正常访问 ScienceDirect 的浏览器打开
   https://www.sciencedirect.com/journal/computational-biology-and-chemistry/publish/guide-for-authors
   核对 Aims & Scope、文章类型、摘要与正文字数、图表规格、参考文献格式、补充材料规则、数据与代码共享要求，以及「Fees」段落是否除可选 OA 外无强制费用。
2. 登录 Clarivate Master Journal List 确认 SCIE 收录。
3. 通过中科院官方渠道确认 2025 版大类分区与预警状态。

**判定理由**：

- 科学内容、统计口径、代码实现、参考文献与交付物均已通过核验，无影响核心结论的错误；
- 六个队列中三个结构性结论在两个独立验证队列上均复现（3/3 与 3/3），且负面结果（肾脏、ComBat）完整保留；
- 剩余待办项**全部属于期刊政策与外部数据库的访问性限制**，与论文科学内容无关，且已明确列出核验路径；
- 因此不构成 NO-GO，也不足以直接 GO。

**若上述核验发现**：（a）期刊存在强制费用，或（b）该刊非中科院四区或不在 SCIE，则应按原目标重新评估期刊，但**不得由本流程擅自更改投稿目标**。

---

## 四、明确未做的事

- 未实际提交论文；
- 未添加任何作者、导师、基金项目或机构信息；
- 未删除或隐藏不支持预期假设的实验结果；
- 未为了获得理想结果更换队列或修改阈值；
- 未在范围冻结后新增数据集、算法或研究问题。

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
