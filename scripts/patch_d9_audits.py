import io
base = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/"

p = base + "SUBMISSION_CHECKLIST.md"
t = io.open(p, encoding="utf-8").read()
t = t.replace(
 "| 9 | 独立验证队列 B（扁桃体） | PASS | C1/C2/C3 复现 3/3；含 JSD 定义、供体数变更原因、组成前后对比，见 VALIDATION_REPORT.md |",
 "| 9 | 补充验证队列 B（扁桃体） | PASS（附协议偏离 D9） | C1/C2/C3 复现 3/3；基因数 19,517 低于协议 20,000 门槛，门槛未放宽，定位为存在协议偏离的补充验证；见 VALIDATION_REPORT.md 第三节 |")
t = t.replace(
 "| 8 | 独立验证队列 A（脑白质） | PASS | C1/C2/C3 复现 3/3 |",
 "| 8 | 独立验证队列 A（脑白质） | PASS | C1/C2/C3 复现 3/3；基因数 20,110 满足门槛，是唯一完全符合原协议的独立验证队列 |")
io.open(p, "w", encoding="utf-8").write(t)
print("checklist updated")

p = base + "FINAL_AUDIT_REPORT.md"
t = io.open(p, encoding="utf-8").read()
t = t.replace("基因数 19,517 低于预设 20,000 阈值", "基因数 19,517 低于协议 20,000 门槛；门槛保留未放宽，扁桃体定位为存在协议偏离（D9）的补充验证")
t = t.replace("| 6 | 不把最小 JSD 等同绝对均衡 |",
 "| 6b | 基因数门槛保留且如实记录 | **PASS** | VALIDATION_PROTOCOL.md 第 9 节（D9）、VALIDATION_REPORT.md 第三节 | 20,000 门槛未修改、未放宽；实际 19,517 如实记录；下载前无法核实的原因逐条说明；扁桃体定位为补充验证 | 需作者在投稿信中同样如实说明 | febe1de |\n| 6 | 不把最小 JSD 等同绝对均衡 |")
io.open(p, "w", encoding="utf-8").write(t)
print("audit report updated")