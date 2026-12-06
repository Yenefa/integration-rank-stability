import io
base = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/"
p = base + "REFERENCES_AUDIT.md"
t = io.open(p, encoding="utf-8").read()
t = t.replace("**核查日期**：2026-12-06", "**核查日期**：2026-12-06（初次）；2026-12-07 追加 4 条 MCDA 文献并重新核实")
t = t.replace("**核查范围**：`PAPER.md` 中出现的全部 DOI（33 条）", "**核查范围**：`PAPER.md` 中出现的全部 DOI（37 条）")
t = t.replace("| 文中出现的 DOI 总数 | 33 |", "| 文中出现的 DOI 总数 | 37 |")
t = t.replace("| Crossref 核实通过 | 31 |", "| Crossref 核实通过 | 35 |")
add = ("| 34 | 10.1002/mcda.407 | Crossref | 期刊论文 | 2007 | Journal of Multi-Criteria Decision Analysis | OK |\n"
       "| 35 | 10.1016/j.ejor.2005.12.037 | Crossref | 期刊论文 | 2007 | European Journal of Operational Research | OK |\n"
       "| 36 | 10.1007/s10994-013-5365-4 | Crossref | 期刊论文 | 2013 | Machine Learning | OK |\n"
       "| 37 | 10.1007/s11047-018-9685-y | Crossref | 期刊论文 | 2018 | Natural Computing | OK |\n")
anchor = "\n## 三、"
if "10.1002/mcda.407" not in t:
    if anchor in t:
        t = t.replace(anchor, "\n" + add + anchor, 1)
    else:
        t = t.rstrip() + "\n\n## 追加核查（2026-12-07）\n\n| # | DOI | 核实来源 | 类型 | 年份 | 期刊/载体 | 状态 |\n|---|---|---|---|---|---|---|\n" + add
io.open(p, "w", encoding="utf-8").write(t)
print("references audit updated; mcda present:", "10.1002/mcda.407" in t)