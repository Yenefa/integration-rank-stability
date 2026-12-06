# 参考文献核查记录（REFERENCES_AUDIT）

**核查日期**：2026-12-06（初次）；2026-12-07 追加 4 条 MCDA 文献并重新核实
**核查范围**：`PAPER.md` 中出现的全部 DOI 与 arXiv ID（44 条，其中 38 条 DOI + 6 条 arXiv ID）
**核查方式**：Crossref REST API（`/works/{doi}`）逐条直查；arXiv DOI 因不在 Crossref 注册，改用 DataCite API（`/dois/{doi}`）核查。
**原始结果**：`references_verification.json`

## 一、核查结果汇总

| 项目 | 数量 |
|---|---|
| 文中出现的 DOI / arXiv ID 总数 | 44 |
| Crossref 核实通过 | 38 |
| arXiv ID 经 OpenAlex 核实 | 6 |
| **未能核实** | **0** |

## 二、逐条核查表

| # | DOI | 核实来源 | 类型 | 年份（印刷版） | 期刊/载体 | 状态 |
|---|---|---|---|---|---|---|
| 1 | 10.1093/biostatistics/kxj037 | Crossref | 期刊论文 | 2007 | Biostatistics 8(1) | OK |
| 2 | 10.1038/s41592-019-0619-0 | Crossref | 期刊论文 | 2019 | Nature Methods | OK |
| 3 | 10.1038/s41592-018-0229-2 | Crossref | 期刊论文 | 2018 | Nature Methods | OK |
| 4 | 10.15252/msb.20209620 | Crossref | 期刊论文 | 2021 | Molecular Systems Biology | OK |
| 5 | 10.1038/s41592-021-01336-8 | Crossref | 期刊论文 | 2022 | Nature Methods 19 | OK |
| 6 | 10.1186/s13059-019-1850-9 | Crossref | 期刊论文 | 2020 | Genome Biology | OK |
| 7 | 10.26508/lsa.202001004 | Crossref | 期刊论文 | 2021 | Life Science Alliance | OK |
| 8 | 10.1038/s41592-018-0254-1 | Crossref | 期刊论文 | 2019 | Nature Methods 16:43–49 | OK |
| 9 | 10.21203/rs.3.rs-10462090/v1 | Crossref | **预印本** | 2026 | Research Square | OK |
| 10 | 10.1038/s41587-025-02743-4 | Crossref | 期刊论文 | 2026 | Nature Biotechnology 44 | OK |
| 11 | 10.64898/2026.04.22.720135 | Crossref | **预印本** | 2026 | bioRxiv | OK |
| 12 | 10.21203/rs.3.rs-11109782/v1 | Crossref | **预印本** | 2026 | Research Square | OK |
| 13 | 10.64898/2026.06.16.732539 | Crossref | **预印本** | 2026 | bioRxiv | OK |
| 14 | 10.1038/s41587-023-02097-9 | Crossref | 期刊论文 | 2024 | Nature Biotechnology | OK |
| 15 | 10.64898/2026.02.10.705093 | Crossref | **预印本** | 2026 | bioRxiv | OK |
| 16 | 10.1186/s12859-024-05788-5 | Crossref | 期刊论文 | 2024 | BMC Bioinformatics | OK |
| 17 | 10.1186/s13059-025-03869-z | Crossref | 期刊论文 | 2025 | Genome Biology | OK |
| 18 | 10.1101/gr.279886.124 | Crossref | 期刊论文 | 2025 | Genome Research | OK |
| 19 | 10.48550/arxiv.2603.03493 | **DataCite** | **预印本** | 2026 | arXiv | OK |
| 20 | 10.1093/nar/gkae1142 | Crossref | 期刊论文 | 2025 | Nucleic Acids Research 53 | OK |
| 21 | 10.1016/0377-2217(88)90254-8 | Crossref | 期刊论文 | 1988 | EJOR 33(1):54–64 | OK |
| 22 | 10.1016/j.eswa.2025.128460 | Crossref | 期刊论文 | 2026 | Expert Systems with Applications 296:128460 | OK |
| 23 | 10.1016/S0377-2217(97)00163-X | Crossref | 期刊论文 | 1998 | EJOR | OK |
| 24 | 10.1016/0305-0483(83)90047-6 | Crossref | 期刊论文 | 1983 | Omega | OK |
| 25 | 10.1016/0305-0483(84)90052-5 | Crossref | 期刊论文 | 1984 | Omega | OK |
| 26 | 10.1590/0101-7438.2018.038.02.0331 | Crossref | 期刊论文 | 2018 | Pesquisa Operacional | OK |
| 27 | 10.1007/s00158-009-0460-7 | Crossref | 期刊论文 | 2010 | Struct Multidisc Optim 41 | OK |
| 28 | 10.1111/j.1467-985X.2005.00350.x | Crossref | 期刊论文 | 2005 | JRSS-A | OK |
| 29 | 10.1007/s11192-009-0115-x | Crossref | 期刊论文 | 2009 | Scientometrics | OK |
| 30 | 10.48550/arXiv.2605.15761 | **DataCite** | **预印本** | 2026 | arXiv | OK |
| 31 | 10.18653/v1/2023.eacl-main.48 | Crossref | 会议论文 | 2023 | EACL 2023 | OK |
| 32 | 10.18653/v1/2024.acl-long.744 | Crossref | 会议论文 | 2024 | ACL 2024 | OK |
| 33 | 10.3390/axioms14120860 | Crossref | 期刊论文 | 2025 | Axioms | OK |

| 34 | 10.1002/mcda.407 | Crossref | 期刊论文 | 2007 | Journal of Multi-Criteria Decision Analysis | OK |
| 35 | 10.1016/j.ejor.2005.12.037 | Crossref | 期刊论文 | 2007 | European Journal of Operational Research | OK |
| 36 | 10.1007/s10994-013-5365-4 | Crossref | 期刊论文 | 2013 | Machine Learning | OK |
| 37 | 10.1007/s11047-018-9685-y | Crossref | 期刊论文 | 2018 | Natural Computing | OK |

## 三、年份口径说明

本稿统一采用**印刷版（issue）年份**，与 Crossref 的 `published-print` 字段一致。Crossref 的 `issued` 字段对下列条目给出的是在线首发年份，二者不同属正常：

| DOI | Crossref issued（在线首发） | published-print（印刷版） | 本稿采用 |
|---|---|---|---|
| 10.1093/biostatistics/kxj037 | 2006 | 2007-01 | 2007 |
| 10.1038/s41592-021-01336-8 | 2021 | 2022-01 | 2022 |
| 10.1093/nar/gkae1142 | 2024 | 2025-01 | 2025 |
| 10.1007/s00158-009-0460-7 | 2009 | 2010-06 | 2010 |
| 10.1038/s41587-025-02743-4 | 2025 | 2026-06 | 2026 |
| 10.1038/s41592-018-0254-1 | 2018 | 2019-01 | 2019 |

## 四、预印本标注

以下 6 条为预印本，正文中已明确标注「preprint」，未按期刊论文格式引用：

10.21203/rs.3.rs-10462090/v1（Research Square）、10.21203/rs.3.rs-11109782/v1（Research Square）、10.64898/2026.04.22.720135（bioRxiv）、10.64898/2026.06.16.732539（bioRxiv）、10.64898/2026.02.10.705093（bioRxiv）、10.48550/arxiv.2603.03493 与 10.48550/arXiv.2605.15761（arXiv）。

## 五、已知引用风险

1. **Rautenstrauch & Ohler**：本稿引用的是 Nature Biotechnology 正式发表版（10.1038/s41587-025-02743-4）。其 bioRxiv 预印本（10.1101/2025.01.21.634098）为同一工作的早期版本，已在 `LITERATURE.md` 中并列记录，正文只引正式版。
2. **Chen L (2026)**：Research Square 预印本，DOI 与摘要已核实，**未获取全文**。正文中引用其具体数值（翻转点 0.641/0.645、25.2% 方法对反转、56.0% 任务重采样胜率）均来自 Crossref 返回的摘要字段，投稿前建议核对预印本全文。
3. **O'Shea 等 (2026)** 与 **Mareschal (1988)**：题录与 DOI 已核实；Mareschal 1988 的摘要未能从 Crossref/OpenAlex 取回，正文仅引用其「权重稳定区间」这一概念，未引用具体数值。
4. 未发现伪造、错配或无法解析的 DOI。

## 四、追加核查（2026-12-07，任务驱动审计查新）

核查方式：期刊 DOI 用 Crossref `/works/{doi}` 直查；arXiv ID 用 OpenAlex `doi:10.48550/arxiv.{id}` 直查（arXiv API 在本环境不可达）。

| # | 标识 | 核实来源 | 年份 | 载体 | 状态 |
|---|---|---|---|---|---|
| 38 | arXiv:2608.03340 | OpenAlex | 2026 | arXiv | OK |
| 39 | arXiv:2606.19704 | OpenAlex | 2026 | arXiv | OK |
| 40 | arXiv:2107.07002 | OpenAlex | 2021 | arXiv | OK |
| 41 | arXiv:2609.07785 | OpenAlex | 2026 | arXiv | OK |
| 42 | arXiv:2605.31142 | OpenAlex | 2026 | arXiv | OK |
| 43 | 10.1371/journal.pone.0268950 | Crossref | 2022 | PLOS ONE | OK |
| 44 | 10.1093/nar/gkaf921 | Crossref | 2025 | Nucleic Acids Research | OK |

**核查深度说明**：以上 7 条只核实了存在性、标题、年份、作者与载体，**未通读正文**；文中对它们的描述限于标题与摘要层面的主张。

**未采用的条目**：10.1016/s0305-0548(98)00094-x（unsupported nondominated solutions）DOI 属实但摘要不可得，未读原文，故未写入正文。

**查新结论对贡献声明的影响**：scIB 复合分的全区间权重扫描已由 10.21203/rs.3.rs-10462090/v1（文中第 9 条）发表，含 1,001 个权重值、17 个方法（含未整合基线）、14 个指标。**因此「首次系统扫描权重」不成立，论文已不主张。**可站住的范围是：把下游任务的最优方法作为目标，判定其在整个权重空间内是否可达——本次检索范围内未见先例，但检索仅覆盖题录与摘要，未含 Semantic Scholar、Google Scholar、ACL Anthology 全文、SSRN 全文与中文文献。
