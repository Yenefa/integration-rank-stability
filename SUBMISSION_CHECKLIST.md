# 投稿前验收清单（SUBMISSION_CHECKLIST）

**目标期刊**：Computational Biology and Chemistry（Elsevier，ISSN 1476-9271）
**目标分区**：2025 版中科院大类四区
**发表路线**：传统订阅（零强制 APC）
**最后更新**：2026-12-06

状态标记：PASS（已验证）/ FAIL（存在缺陷）/ BLOCKED（需人工完成）/ PENDING（依赖未完成实验）

---

## 一、科学内容

| # | 项目 | 状态 | 证据 |
|---|---|---|---|
| 1 | 预注册方案与偏离记录完整 | PASS | `PREREGISTRATION.md`（D1–D8） |
| 2 | 临界权重公式正确且有单元测试 | PASS | `rankinversion.py`、`tests/test_rank_inversion.py`（11/11 通过） |
| 3 | 两类稳定性余量分别报告 | PASS | `rank_inversion_audit.json`，与外部独立复算逐位一致 |
| 4 | scANVI 标签公平性分析 | PASS | `09_scanvi_fairness.py`，指标分类已修正 |
| 5 | Kendall W 并列修正与不确定性分层 | PASS | `07_kendall_audit.py`，总体不确定性标注为不可估计 |
| 6 | 肾脏 iLISI 诊断含置换对照与邻域敏感性 | PASS | `08_cilisi_diagnostic.py` |
| 7 | 创新性表述已限定范围 | PASS | `PAPER.md`「Scope of the claims」一节 |
| 8 | 独立验证队列 A（脑白质） | PASS | C1/C2/C3 复现 3/3；基因数 20,110 满足门槛，是唯一完全符合原协议的独立验证队列 |
| 9 | 独立验证队列 B（扁桃体） | PASS | C1/C2/C3 复现 3/3；含 JSD 定义、供体数变更原因、组成前后对比，见 `VALIDATION_REPORT.md` |
| 10 | 全文数字与结果文件一致 | PASS | `consistency_audit.csv`，33 项检查全部通过 |

| 11 | 下游后果分析（冠军变化是否改变生物学结论） | PASS（事后分析 D10） | 3 队列 × 5 方法重算 embedding（15 次重算，非新实验条件）；四类下游读数；结论：无监督方法间冠军变化几乎不改变下游结论，差异主要来自标签使用 |

| 12 | 任务驱动的权重审计与任务最优可达性 | PASS（事后分析 D10） | 3 个任务 × 4 队列；血液与脑队列注释任务的最优方法不可达（可达窗口为空）；已改用精确上包络，与 1001 点扫描结论一致；T2 标注为传导式评估，不宣称对未知供体泛化；T3 表述为未观察到明显性能差异 |

## 二、交付物

| 文件 | 状态 |
|---|---|
| `PAPER.md` | PASS |
| `SUPPLEMENTARY.md` | PASS（6 个队列） |
| `COVER_LETTER.md` | PASS（作者信息留空待填） |
| `VALIDATION_REPORT.md` | PASS |
| `CODE_AUDIT.md` | PASS |
| `REPRODUCIBILITY.md` | PASS |
| `REFERENCES_AUDIT.md` | PASS（33/33 DOI 核实） |
| `SUBMISSION_CHECKLIST.md` | 本文件 |
| 图表 fig2–fig6 | PASS |
| 单元测试 | PASS |
| Google Drive 总索引 | PASS（扁桃体完成后更新） |

## 三、期刊适配（核验于 2026-12-06）

| 项目 | 状态 | 结论与来源 |
|---|---|---|
| 零强制 APC | **PASS** | Elsevier 官方定价页：「Authors publishing in hybrid journals can publish under the subscription model at no cost」。期刊在官方 APC 价目表中标注为 Hybrid Open Access（OA 可选，USD 3,200，不含税） |
| AI 披露政策 | **PASS** | Elsevier 统一政策：写作阶段使用 AI 须在稿件中加独立声明段；研究过程中使用 AI 须在 Methods 详述工具名、版本、开发者；AI 不得署名 |
| 投稿系统 | PASS | Editorial Manager：https://www.editorialmanager.com/cbac/ |
| SCIE 收录 | **BLOCKED** | Clarivate MJL 需登录，公开 API 返回 400；出版商页显示 Impact Factor 3.4（仅 SCIE/SSCI 期刊有 IF），属间接证据 |
| 2025 版中科院分区 | **BLOCKED** | 官方 fenqu.casisd.cn 本机不可达；第三方（维普）标注「中科院 4 区」，不可作为唯一依据 |
| Aims and Scope 全文 | **BLOCKED** | ScienceDirect 对本机 IP 返回人机验证 |
| 文章类型与字数/摘要要求 | **BLOCKED** | 同上 |
| 图表与参考文献格式 | **BLOCKED** | 同上 |
| 期刊级数据/代码共享要求 | **BLOCKED** | 同上（出版商级政策已核实，期刊级未核实） |
| 期刊级费用条款（投稿费/超页费/彩图费） | **BLOCKED** | 同上；Elsevier 混合刊通行做法为无此类费用，但需人工确认 |

### 需要人工完成的核验（BLOCKED 项）

请用浏览器（可正常访问 ScienceDirect 的网络环境）打开下列页面确认：

1. https://www.sciencedirect.com/journal/computational-biology-and-chemistry/publish/guide-for-authors
   — 核对 Aims and Scope、文章类型、摘要与正文字数、图表规格、参考文献格式、补充材料规则、数据与代码共享要求；
   — 重点核对「Fees」段落，确认除可选 OA APC 外无强制费用。
2. https://mjl.clarivate.com/search-results
   — 登录后确认 SCIE 收录状态。
3. 中科院分区表官方渠道
   — 确认 2025 版大类分区与是否在预警名单内。

## 四、投稿前必须由作者补充的信息

- [ ] 作者姓名、机构、ORCID、通讯作者联系方式
- [ ] 基金资助信息（如有）
- [ ] 致谢（如有）
- [ ] 利益冲突声明
- [ ] AI 使用声明（按 Elsevier 模板）
- [ ] 推荐/回避审稿人（可选）
- [ ] 确认目标期刊分区与 SCIE 状态（见上）

**说明**：以上信息一律未由分析流程填写，也未添加任何作者、导师、基金或机构。

## 五、禁止事项（已遵守）

- 未实际提交论文；
- 未删除不支持预期假设的实验结果（肾脏队列的负面结果、ComBat 的低分均完整保留）；
- 未为了获得理想结果更换队列或修改阈值（扁桃体为 D8 登记的增补队列，脑队列结果完整保留）；
- 未在论文中残留互相冲突的运行次数描述（一致性审计已检查）。
