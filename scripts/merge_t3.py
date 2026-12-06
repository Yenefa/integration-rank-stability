import pandas as pd, os
R = os.path.expanduser("~/research/bplus")
d = pd.read_csv(f"{R}/task_readouts.csv")
w = pd.read_csv(f"{R}/task_T3_within_donor.csv")
w["cohort"] = "Brain"
d = d.drop(columns=[c for c in ["T3_within_donor_accuracy", "T3_n_strata"] if c in d.columns])
d = d.merge(w[["cohort", "method", "T3_within_donor_accuracy", "n_strata"]],
            on=["cohort", "method"], how="left")
d = d.rename(columns={"n_strata": "T3_n_strata"})
d.to_csv(f"{R}/task_readouts.csv", index=False)
print(d.to_string(index=False))
