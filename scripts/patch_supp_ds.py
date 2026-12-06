import io
base = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/"

# add supplementary section for downstream
p = base + "scripts/make_supplementary.py"
t = io.open(p, encoding="utf-8").read()
anchor = 'out += ["", "## S8. Referenced files", ""]'
add = '''out += ["", "## S8. Downstream consequence readouts (deviation D10)", ""]
for name, d in [("Bone marrow", "results"), ("Blood", "results_blood"), ("Tonsil", "results_tonsil")]:
    ps = f"{R}/{d}/downstream_summary.csv"
    if not os.path.exists(ps):
        continue
    out += [f"### {name}", ""]
    out.append(md_table(pd.read_csv(ps).round(4).reset_index(drop=True)))
    pt = f"{R}/{d}/downstream_by_type.csv"
    if os.path.exists(pt):
        tb = pd.read_csv(pt)
        rare = tb[tb.is_rare]
        if len(rare):
            out += ["", "Rare types (< 2% of cohort):", ""]
            out.append(md_table(rare[["method", "cell_type", "fraction", "silhouette",
                                     "knn_purity", "best_cluster_f1", "transfer_accuracy"]].round(4).reset_index(drop=True)))
    out.append("")
'''
t = t.replace(anchor, add + anchor.replace("S8", "S9"))
io.open(p, "w", encoding="utf-8").write(t)
print("supplementary generator updated")
