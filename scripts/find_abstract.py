import io, re
p = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/PAPER.md"
t = io.open(p, encoding="utf-8").read()
i = t.find("Two independent validation cohorts")
print("found at:", i)
if i >= 0:
    print("snippet:", repr(t[i:i+400]))
