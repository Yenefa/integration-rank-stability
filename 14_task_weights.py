"""Task-driven weight selection and ranking audit.

For each cohort and each research task we ask three questions:
  Q1  If a researcher picks the method by the composite score at weight w, what task
      performance do they get?  -> task_score(w) = score[champion(w)]
  Q2  Is the conventional weight (0.4) the best weight for this task, and what does
      using it cost?
  Q3  Can the composite ever select the task-optimal method, i.e. is there a weight
      window in which champion(w) equals the best method for that task?

All of this is computed from existing results: composite scores from runs_normalised.csv
and task scores from task_readouts.csv. No integration is re-run.
"""
import os, json, numpy as np, pandas as pd

R = os.path.expanduser("~/research/bplus")
W_PRE = 0.4
TASKS = {"T1_rare_recovery_f1": "rare population identification",
         "T2_annotation_macro_f1": "cell annotation (author labels)",
         "T3_within_donor_accuracy": "disease-state preservation (MS lesion, within donor)"}
COHORTS = [("Bone marrow", "results"), ("Blood", "results_blood"),
           ("Tonsil", "results_tonsil"), ("Brain", "results_brain")]

tr = pd.read_csv(f"{R}/task_readouts.csv")
rows = []
for cohort, d in COHORTS:
    p = f"{R}/{d}/runs_normalised.csv"
    if not os.path.exists(p) or cohort not in set(tr.cohort):
        continue
    g = pd.read_csv(p).groupby("method")[["batch_score", "bio_score"]].mean()
    sub = tr[tr.cohort == cohort].set_index("method")
    ws = np.linspace(0, 1, 1001)
    for col, tname in TASKS.items():
        if col not in sub.columns or sub[col].isna().all():
            continue
        s = sub[col].astype(float)
        best_method = s.idxmax(); best_score = float(s.max())
        # champion(w)
        champ = np.array([g.index[int(np.argmax(ws[i] * g.batch_score + (1 - ws[i]) * g.bio_score))]
                          for i in range(len(ws))])
        ts = np.array([float(s.get(c, np.nan)) for c in champ])
        i_best = int(np.nanargmax(ts)); w_best = float(ws[i_best])
        i_pre = int(round(W_PRE * 1000))
        champ_pre = champ[i_pre]; score_pre = float(ts[i_pre])
        # weight window in which the champion is the task-optimal method
        win = ws[champ == best_method]
        rows.append({
            "cohort": cohort, "task": tname, "readout": col,
            "champion_at_w0.4": champ_pre, "task_score_at_w0.4": round(score_pre, 4),
            "best_weight_for_task": round(w_best, 3),
            "champion_at_best_weight": champ[i_best],
            "task_score_at_best_weight": round(float(ts[i_best]), 4),
            "loss_from_using_w0.4": round(float(ts[i_best] - score_pre), 4),
            "task_optimal_method": best_method, "task_optimal_score": round(best_score, 4),
            "gap_composite_vs_task_optimum": round(best_score - float(ts[i_best]), 4),
            "window_where_champion_is_task_optimal": (f"[{win.min():.3f}, {win.max():.3f}]"
                                                     if len(win) else "empty"),
            "composite_can_select_task_optimum": bool(len(win) > 0),
            "decision_changes_with_weight": bool(champ_pre != champ[i_best]),
        })

df = pd.DataFrame(rows)
df.to_csv(f"{R}/task_weight_audit.csv", index=False)
pd.set_option("display.width", 250)
print(df.to_string(index=False))
print("\nTASK_WEIGHT_AUDIT_DONE")