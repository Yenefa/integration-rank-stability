import io
base = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/"

p = base + "SUBMISSION_CHECKLIST.md"
t = io.open(p, encoding="utf-8").read()
row = "| 11 | 下游后果分析（冠军变化是否改变生物学结论） | PASS（事后分析 D10） | 3 队列 × 5 方法重算 embedding（15 次重算，非新实验条件）；四类下游读数；结论：无监督方法间冠军变化几乎不改变下游结论，差异主要来自标签使用 |"
t = t.replace("## 二、交付物", row + "\n\n## 二、交付物")
io.open(p, "w", encoding="utf-8").write(t)
print("checklist updated")

p = base + "FINAL_AUDIT_REPORT.md"
t = io.open(p, encoding="utf-8").read()
newrow = "| 23 | 下游后果分析（事后 D10） | **PASS** | PAPER.md 新增小节、downstream_summary.csv / downstream_by_type.csv / downstream_supervision_split.csv | 3 队列 × 5 方法 × 1 种子重算 embedding（15 次重算，非新实验条件；180 次实验运行数不变）；四类下游读数；无监督方法间差异为 scANVI 差距的 1/4–1/18 | 仅覆盖 3/6 队列、单一种子；scANVI 对比受标签使用混淆，不能作因果解释 | c400881 |"
t = t.replace("| 22 | 未越权操作 |", newrow + "\n| 22 | 未越权操作 |")
t = t.replace("| 整合运行 | 180（6 × 30） |", "| 整合运行（实验） | 180（6 × 30） |\n| 为取回 embedding 的重算 | 15（3 队列 × 5 方法 × 1 种子，t100；同设计同种子，非新实验条件） |")
io.open(p, "w", encoding="utf-8").write(t)
print("audit report updated")