"""Task-driven weight audit using the exact upper envelope.

Replaces the earlier 1001-point weight scan with the exact winner trajectory from
rankinversion.py, so that a very narrow reachable window cannot be misjudged as empty.

For each cohort and task:
  Q1  which method does the composite select in each exact weight segment, and what task
      score does that give?
  Q2  what does the conventional weight 0.4 cost relative to the best reachable segment?
  Q3  is the task-optimal method reachable at all, i.e. is it among the winners of some
      exact segment?
"""
import os, sys, json, numpy as np, pandas as pd
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from rankinversion import analyse_all, winner_trajectory, margins

R = os.path.expanduser("~/research/bplus")
W_PRE = 0.4
TASKS = {"T1_rare_recovery_f1": "rare population identification",
         "T2_annotation_macro_f1": "cell annotation (author labels, transductive)",
         "T3_within_donor_accuracy": "disease-state preservation (MS lesion, within donor)"}
COHORTS = [("Bone marrow", "results"), ("Blood", "results_blood"),
           ("Tonsil", "results_tonsil"), ("Brain", "results_brain")]

def fmt_intervals(segs):
    return "; ".join(f"[{lo:.6f}, {hi:.6f}]" for lo, hi in segs) if segs else "empty"

tr = pd.read_csv(f"{R}/task_readouts.csv")
rows = []
for cohort, d in COHORTS:
    p = f"{R}/{d}/runs_normalised.csv"
    if not os.path.exists(p) or cohort not in set(tr.cohort):
        continue
    g = pd.read_csv(p).groupby("method")[["batch_score", "bio_score"]].mean()
    scores = {m: (float(g.loc[m, "batch_score"]), float(g.loc[m, "bio_score"])) for m in g.index}
    segs = winner_trajectory(scores)
    mg = margins(scores, W_PRE)
    sub = tr[tr.cohort == cohort].set_index("method")
    print(f"\n=== {cohort} === exact winner segments: {len(segs)}")
    for lo, hi, w in segs:
        print(f"   w in [{lo:.6f}, {hi:.6f}] -> {w}")

    for col, tname in TASKS.items():
        if col not in sub.columns or sub[col].isna().all():
            continue
        s = sub[col].astype(float)
        best_method = s.idxmax(); best_score = float(s.max())

        # task score attainable in each exact segment (ties: best among tied winners)
        seg_score = []
        for lo, hi, w in segs:
            vals = [float(s[m]) for m in w if m in s.index and s[m] == s[m]]
            seg_score.append(max(vals) if vals else np.nan)
        i_best = int(np.nanargmax(seg_score))
        best_lo, best_hi, best_w = segs[i_best][0], segs[i_best][1], segs[i_best][2]

        # segment containing w_pre
        i_pre = next(i for i, (lo, hi, w) in enumerate(segs) if lo <= W_PRE <= hi)
        pre_w = segs[i_pre][2]; pre_score = seg_score[i_pre]

        reach = [(lo, hi) for lo, hi, w in segs if best_method in w]

        rows.append({
            "cohort": cohort, "task": tname, "readout": col,
            "winners_at_w0.4": "; ".join(pre_w),
            "task_score_at_w0.4": round(pre_score, 4),
            "best_segment": f"[{best_lo:.6f}, {best_hi:.6f}]",
            "winners_in_best_segment": "; ".join(best_w),
            "task_score_at_best_segment": round(seg_score[i_best], 4),
            "loss_from_using_w0.4": round(seg_score[i_best] - pre_score, 4),
            "task_optimal_method": best_method, "task_optimal_score": round(best_score, 4),
            "unreachable_gap": round(best_score - seg_score[i_best], 4),
            "reachable_window": fmt_intervals(reach),
            "task_optimum_reachable": bool(len(reach) > 0),
            "n_exact_segments": len(segs),
        })

df = pd.DataFrame(rows)
df.to_csv(f"{R}/task_weight_audit.csv", index=False)
pd.set_option("display.width", 260)
print("\n=== task-optimum reachability (exact envelope) ===")
print(df.to_string(index=False))
print("\nTASK_WEIGHT_AUDIT_DONE")