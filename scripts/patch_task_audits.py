import io
base = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/"

p = base + "PREREGISTRATION.md"
t = io.open(p, encoding="utf-8").read()
old = "- 判定：事后探索性分析，用于判断「排名不稳定性」是否具有下游后果；**不得**用于替代主结论，**不得**表述为预注册检验，且须在论文中与主分析分开呈现。"
add = "- 追加内容（2026-12-06 晚）：在取回的 embedding 上定义三个具体研究任务——稀有细胞群识别（T1）、作者细粒度标签下的细胞注释（T2）、供体内部的疾病状态保存（T3，仅脑队列可用）——并做任务驱动的权重审计：对每个任务检查是否存在某个权重使复合得分冠军恰为该任务的最优方法。"
new = add + "\n" + old
n = t.count(old)
t = t.replace(old, new)
io.open(p, "w", encoding="utf-8").write(t)
print("prereg updated:", n)

p = base + "SUBMISSION_CHECKLIST.md"
t = io.open(p, encoding="utf-8").read()
row = "| 12 | 任务驱动的权重审计（T1/T2/T3） | PASS（事后分析 D10） | 3 个任务 × 4 队列；脑队列排行榜最稳定却无法在任何权重下选中注释任务的最优方法；T3 供体内划分为负结果 |"
if "任务驱动的权重审计" not in t:
    t = t.replace("## 二、交付物", row + "\n\n## 二、交付物")
io.open(p, "w", encoding="utf-8").write(t)
print("checklist updated")

p = base + "FINAL_AUDIT_REPORT.md"
t = io.open(p, encoding="utf-8").read()
newrow = "| 24 | 任务驱动权重审计（T1/T2/T3） | **PASS** | PAPER.md 新增小节、task_readouts.csv、task_weight_audit.csv、task_T3_within_donor.csv | 4 队列 × 3 任务；脑队列排行榜最稳定但无法在任何权重下选中注释任务最优方法（unintegrated 0.739 vs 冠军 Harmony 0.666）；血液注释任务最优为 ComBat 而复合得分永远选不到；T3 供体内划分为负结果 | T3 仅脑队列可用；T2 为单次划分；T1 受 scANVI 标签使用混淆 | ac42bd8 |"
if "任务驱动权重审计" not in t:
    t = t.replace("| 22 | 未越权操作 |", newrow + "\n| 22 | 未越权操作 |")
io.open(p, "w", encoding="utf-8").write(t)
print("audit report updated")