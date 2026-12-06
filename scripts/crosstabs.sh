. ~/research/venv/bin/activate
python - <<'PY'
import anndata as ad, os, pandas as pd
base = os.path.expanduser("~/research/bplus/data")
b = ad.read_h5ad(f"{base}/prep_brain_t100.h5ad", backed="r")
print("=== brain: donor x Lesion ===")
print(pd.crosstab(b.obs["donor"].astype(str), b.obs["Lesion"].astype(str)).to_string())
print("=== brain: donor x disease ===")
print(pd.crosstab(b.obs["donor"].astype(str), b.obs["disease"].astype(str)).to_string())
t = ad.read_h5ad(f"{base}/prep_tonsil_t100.h5ad", backed="r")
print("=== tonsil: donor x recurrent_tonsillitis ===")
print(pd.crosstab(t.obs["donor"].astype(str), t.obs["recurrent_tonsillitis"].astype(str)).to_string())
print("=== tonsil: donor x obstructive_sleep_apnea ===")
print(pd.crosstab(t.obs["donor"].astype(str), t.obs["obstructive_sleep_apnea"].astype(str)).to_string())
PY