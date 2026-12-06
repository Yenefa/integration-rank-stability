# 投稿前验收清单（SUBMISSION_CHECKLIST）

**论文标题**：_Beyond Ranking Stability: A Task-Aware Audit of Single-Cell Batch-Integration Benchmarks_  
**作者**：Shuaichao An（安帅潮），School of Big Data and Artificial Intelligence, Zhengzhou University of Science and Technology, Zhengzhou, Henan, China  
**ORCID**：https://orcid.org/0009-0002-0918-5761  
**通讯邮箱**：sca331613@gmail.com  
**目标期刊**：_Computational Biology and Chemistry_（Elsevier，ISSN 1476-9271）  
**发表路线**：传统订阅（零强制 APC）  
**最后更新**：2026-12-07（基于最新封版 `cfd3833` 完成最终投稿润色、作者信息补全、Fig. 1–7 + Graphical Abstract 重绘与 Word/PDF 投稿包生成）

状态标记：PASS（已验证）/ FAIL（存在缺陷）/ BLOCKED（需人工完成）

---

## 一、科学内容与一致性

| #   | 项目                                         | 状态 | 证据                                                                                                                                                                                                         |
| --- | -------------------------------------------- | ---- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1   | 预注册方案与偏离记录完整                     | PASS | `PREREGISTRATION.md`（D1–D6, D4b, D10）、`VALIDATION_PROTOCOL.md`（D7–D9）                                                                                                                                   |
| 2   | 临界权重公式正确且有单元测试                 | PASS | `rankinversion.py`、`tests/test_rank_inversion.py`（11/11 通过）                                                                                                                                             |
| 3   | 两类稳定性余量分别报告                       | PASS | `figures*/rank_inversion_audit.json`，正文 Table 4 与 Table S3 逐位一致                                                                                                                                      |
| 4   | scANVI 标签公平性分析                        | PASS | `09_scanvi_fairness.py`，Methods/Results/Table 6 统一为唯一 label-free 指标 = iLISI，含扁桃体行，脑队列 scVI 排名已修正为 4                                                                                  |
| 5   | Kendall's W 并列修正与四类不确定性分层       | PASS | `07_kendall_audit.py`，全文已统一采用配对种子区间并清除旧版「95% CI」/旧数值残留，总体不确定性标注为不可估计                                                                                                 |
| 6   | 肾脏 iLISI 诊断含置换对照与邻域敏感性        | PASS | `08_cilisi_diagnostic.py`、Table S7                                                                                                                                                                          |
| 7   | 创新性表述与优先权边界精确                   | PASS | `PAPER.md` Section 4.2 & 4.3（明确致谢 Chen 2026、SMAA/ROR/MCDA 及 benchmark validity 文献，不作优先权主张）                                                                                                 |
| 8   | 独立验证队列 A（脑白质）                     | PASS | C1/C2/C3 复现 3/3；基因数 20,110 满足门槛，唯一完全符合原协议的独立验证队列                                                                                                                                  |
| 9   | 补充验证队列 B（扁桃体，偏离 D9）            | PASS | C1/C2/C3 复现 3/3；已在 `PAPER.md` 与 `COVER_LETTER.md` 中如实披露 D9（19,517 < 20,000 基因，门槛保留未放宽）                                                                                                |
| 10  | 下游后果分析（事后 D10）                     | PASS | 3 队列 × 5 方法（15 次重算）下游监督分离表 Table 8 & Table S8                                                                                                                                                |
| 11  | 任务驱动权重审计与任务最优可达性（事后 D10） | PASS | 4 队列 × 3 任务（共 20 次 embedding 重算，180 次实验运行数不变）；精确上包络 Table 9、Table S9 与 Fig. 7；T2 标注传导式评估；T3 表述为未观察到明显差异；脑队列 Harmony 准确表述为倒数第二                    |
| 12  | 全文数字、引用与期刊规范一致性               | PASS | `scripts/consistency_audit.py` 全量通过（6 队列数据、9 个任务审计项、摘要 ≤ 250 词、5 条 Highlights ≤ 85 字符、44/44 文献全引用与字母序、Fig. 1–7 & Table 1–9、3000×1200 px 图文摘要、零旧版数值与格式泄露） |

---

## 二、目标期刊（Elsevier）最终交付物

| 文件                                                                    | 状态 | 说明                                                                                                                                   |
| ----------------------------------------------------------------------- | ---- | -------------------------------------------------------------------------------------------------------------------------------------- |
| `PAPER.md`                                                              | PASS | 完整定稿（已填入作者 Shuaichao An、单位、ORCID、邮箱、独作 CRediT、无资助声明、44/44 Elsevier-Harvard 文献、Table 1–9、Fig. 1–7 图注） |
| `COVER_LETTER.md`                                                       | PASS | 已同步新标题、任务最优可达性核心结论、D9 透明披露、完整作者信息及 5 位已核验机构邮箱的独立推荐审稿人                                   |
| `SUPPLEMENTARY.md`                                                      | PASS | Tables S1–S10（含 D10 下游表 S8、任务审计逐法表 S9、8 个数据集 SHA-256 表 S10）与 S11 文件索引                                         |
| `figures/fig1_framework.{png,pdf}` – `fig7_task_reachability.{png,pdf}` | PASS | 全套 7 张出版级主图（300 DPI PNG + 矢量 PDF）及 5 个队列分图                                                                           |
| `figures/graphical_abstract.{png,pdf}`                                  | PASS | 符合 Elsevier 200:500 比例与 ≥ 531×1328 px / 300 DPI 规范（3000×1200 px）的图文摘要，直观呈现「稳定性 ≠ 任务最优」核心发现             |
| `submission/Manuscript_CBAC.docx` & `.pdf`                              | PASS | 可直接上传 Elsevier Editorial Manager 的主稿 Word 文件与视觉核验 PDF                                                                   |
| `submission/Highlights_CBAC.docx`                                       | PASS | 独立 Highlights Word 文件（5 条均 ≤ 85 字符）                                                                                          |
| `submission/Cover_Letter_CBAC.docx`                                     | PASS | 独立 Cover Letter Word 文件                                                                                                            |
| `submission/Supplementary_Material_CBAC.docx`                           | PASS | 独立 Supplementary Material Word 文件（Tables S1–S10）                                                                                 |

---

## 三、投稿前需作者最终确认的事项

- [x] 作者姓名、单位、ORCID（`0009-0002-0918-5761`）、通讯邮箱（`sca331613@gmail.com`）已填入
- [x] CRediT 独作贡献声明、无资助声明、无利益冲突声明、致谢已填入
- [x] 5 位同领域独立推荐审稿人（含已核验的机构邮箱）已填入 `COVER_LETTER.md` / `Cover_Letter_CBAC.docx`
- [x] **AI 使用声明已如实填写**：在 `PAPER.md` 与 `submission/Manuscript_CBAC.docx` 的 `Declaration of generative AI...` 段中已声明 OpenAI Codex、DeepSeek Harness 与 Google Antigravity（零占位符残留）
- [ ] **公开 GitHub 仓库或生成 Zenodo DOI**：当前 `Yenefa/integration-rank-stability` 仍为 `PRIVATE`，投稿前请在 GitHub Settings 设为 Public（或打包上传 Zenodo 获取永久 DOI 供审稿人访问）
- [ ] **三项浏览器核验（BLOCKED 项）**：
  1. https://www.sciencedirect.com/journal/computational-biology-and-chemistry/publish/guide-for-authors （核对 Aims & Scope 与 Fees 段无隐藏强制费用）；
  2. https://mjl.clarivate.com/search-results （登录确认 SCIE 收录）；
  3. 中科院期刊分区表官方渠道（确认 2025 版分区及非预警）。
