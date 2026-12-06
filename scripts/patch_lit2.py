import io
base = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/"
p = base + "REFERENCES_AUDIT.md"
t = io.open(p, encoding="utf-8").read()
t = t.replace("**核查范围**：`PAPER.md` 中出现的全部 DOI（37 条）", "**核查范围**：`PAPER.md` 中出现的全部 DOI 与 arXiv ID（44 条，其中 38 条 DOI + 6 条 arXiv ID）")
t = t.replace("| 文中出现的 DOI 总数 | 37 |", "| 文中出现的 DOI / arXiv ID 总数 | 44 |")
t = t.replace("| Crossref 核实通过 | 35 |", "| Crossref 核实通过 | 38 |")
t = t.replace("| DataCite 核实通过（arXiv 预印本） | 2 |", "| arXiv ID 经 OpenAlex 核实 | 6 |")
add = """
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
"""
t = t.rstrip() + "\n" + add
io.open(p, "w", encoding="utf-8").write(t)
print("references audit updated")