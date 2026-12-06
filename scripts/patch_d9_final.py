import io
base = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/"
p = base + "FINAL_AUDIT_REPORT.md"
t = io.open(p, encoding="utf-8").read()
old = "| 6b | 基因数门槛保留且如实记录 | **PASS** | VALIDATION_PROTOCOL.md 第 9 节（D9）、VALIDATION_REPORT.md 第三节 | 20,000 门槛未修改、未放宽；实际 19,517 如实记录；下载前无法核实的原因逐条说明；扁桃体定位为补充验证 | 需作者在投稿信中同样如实说明 | febe1de |"
new = "| 6b | 基因数纳入标准保留且如实记录 | **PASS（结案）** | VALIDATION_PROTOCOL.md 第 9 节（D9）、VALIDATION_REPORT.md 第三节 | 20,000 门槛未修改、未放宽；实际 19,517 如实记录；已界定为「未满足本研究自定纳入标准」而非「非全转录组」或「失去科学有效性」；接口字段与 SSL 故障两项陈述已标注为依据 Agent 执行报告、未经独立技术核验 | 需作者在投稿信中同样如实说明 | 74913af |"
n = t.count(old)
t = t.replace(old, new)
t = t.replace("**协议偏离**：D9 —— 扁桃体数据集基因数 19,517 低于协议 20,000 门槛（门槛保留未放宽），故该队列定位为存在协议偏离的补充验证；完全符合原协议的独立验证队列仅脑白质一个。",
              "**协议偏离**：D9 —— 扁桃体数据集基因数 19,517 未达到本研究自定的 20,000 纳入标准（标准保留未放宽）。该数据集仍为全转录组测序（全转录组与靶向的区别取决于实验技术而非基因数），问题在于未满足自定纳入标准，而非失去科学有效性。扁桃体定位为独立补充验证，全部 30 次结果保留，不再追加实验。**本项已结案，不构成阻止投稿的重大缺陷。**")
io.open(p, "w", encoding="utf-8").write(t)
print("audit report updated, replacements:", n)