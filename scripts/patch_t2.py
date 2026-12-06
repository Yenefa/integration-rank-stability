import io
p = "/mnt/c/Users/安帅潮/Documents/deepseek-harness/default-workspace/public-data-research/bplus/13_task_readouts.py"
t = io.open(p, encoding="utf-8").read()
old = """        if fine is not None:
            tr, te = train_test_split(np.arange(len(fine)), test_size=0.5, random_state=0, stratify=fine)
            clf = KNeighborsClassifier(n_neighbors=K).fit(emb[tr], fine[tr])
            pred = clf.predict(emb[te])
            rec["T2_annotation_macro_f1"] = round(float(f1_score(fine[te], pred, average="macro")), 4)
        else:
            rec["T2_annotation_macro_f1"] = None"""
new = """        if fine is not None:
            # author labels can contain classes with a single cell, which stratified
            # splitting cannot handle; such classes are excluded and counted
            vc = pd.Series(fine).value_counts()
            keep = vc[vc >= 10].index.to_numpy()
            sel = np.isin(fine, keep)
            rec["T2_classes_excluded"] = int(len(vc) - len(keep))
            rec["T2_cells_excluded"] = int((~sel).sum())
            f2 = fine[sel]; e2 = emb[sel]
            tr, te = train_test_split(np.arange(len(f2)), test_size=0.5, random_state=0, stratify=f2)
            clf = KNeighborsClassifier(n_neighbors=K).fit(e2[tr], f2[tr])
            pred = clf.predict(e2[te])
            rec["T2_annotation_macro_f1"] = round(float(f1_score(f2[te], pred, average="macro")), 4)
        else:
            rec["T2_annotation_macro_f1"] = None"""
n = t.count(old)
t = t.replace(old, new)
io.open(p, "w", encoding="utf-8").write(t)
print("patched:", n)
