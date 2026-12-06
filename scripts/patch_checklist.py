import io
p = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/SUBMISSION_CHECKLIST.md"
t = io.open(p, encoding="utf-8").read()
t = t.replace("| 9 | 独立验证队列 B（扁桃体） | **PENDING** | 数据下载中，完成后补入 |",
              "| 9 | 独立验证队列 B（扁桃体） | PASS | C1/C2/C3 复现 3/3；含 JSD 定义、供体数变更原因、组成前后对比，见 `VALIDATION_REPORT.md` |")
t = t.replace("| 10 | 全文数字与结果文件一致 | PASS（1 项待扁桃体） | `consistency_audit.csv`，32 项检查中 31 项通过 |",
              "| 10 | 全文数字与结果文件一致 | PASS | `consistency_audit.csv`，33 项检查全部通过 |")
t = t.replace("| `SUPPLEMENTARY.md` | PASS（扁桃体完成后重新生成） |", "| `SUPPLEMENTARY.md` | PASS（6 个队列） |")
t = t.replace("| `VALIDATION_REPORT.md` | **PENDING**（依赖扁桃体） |", "| `VALIDATION_REPORT.md` | PASS |")
io.open(p, "w", encoding="utf-8").write(t)
print("checklist updated")