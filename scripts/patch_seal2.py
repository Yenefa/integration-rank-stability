import io
base = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/"

p = base + "SUBMISSION_CHECKLIST.md"
t = io.open(p, encoding="utf-8").read()
old = "| 12 | 任务驱动的权重审计（T1/T2/T3） | PASS（事后分析 D10） | 3 个任务 × 4 队列；脑队列排行榜最稳定却无法在任何权重下选中注释任务的最优方法；T3 供体内划分为负结果 |"
new = "| 12 | 任务驱动的权重审计与任务最优可达性 | PASS（事后分析 D10） | 3 个任务 × 4 队列；血液与脑队列注释任务的最优方法不可达（可达窗口为空）；已改用精确上包络，与 1001 点扫描结论一致；T2 标注为传导式评估，不宣称对未知供体泛化；T3 表述为未观察到明显性能差异 |"
n = t.count(old)
t = t.replace(old, new)
io.open(p, "w", encoding="utf-8").write(t)
print("checklist:", n)

p = base + "FINAL_AUDIT_REPORT.md"
t = io.open(p, encoding="utf-8").read()
old2 = "脑队列排行榜最稳定但无法在任何权重下选中注释任务最优方法（unintegrated 0.739 vs 冠军 Harmony 0.666）；血液注释任务最优为 ComBat 而复合得分永远选不到；T3 供体内划分为负结果"
new2 = "脑队列排行榜最稳定但无法在任何权重下选中注释任务最优方法（unintegrated 0.739 vs 冠军 Harmony 0.666）；血液注释任务最优为 ComBat 而复合得分永远选不到（不可达缺口 0.100）；已改用精确上包络，与 1001 点扫描结论一致；T2 标注为传导式评估；T3 表述为未观察到明显差异"
m = t.count(old2)
t = t.replace(old2, new2)
io.open(p, "w", encoding="utf-8").write(t)
print("audit report:", m)