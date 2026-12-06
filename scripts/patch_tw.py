import io
p = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/14_task_weights.py"
t = io.open(p, encoding="utf-8").read()
t = t.replace('"T3_lesion_accuracy": "disease-state preservation (MS lesion type)"}',
              '"T3_within_donor_accuracy": "disease-state preservation (MS lesion, within donor)"}')
io.open(p, "w", encoding="utf-8").write(t)
print("weight audit task key updated")
