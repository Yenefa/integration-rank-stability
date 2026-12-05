. ~/research/venv/bin/activate
python - <<'PY'
import inspect, scib
from scib import metrics as m
print("metrics attrs:", [a for a in dir(m) if not a.startswith("_")])
from scib.metrics import lisi as lisi_mod
print("lisi module attrs:", [a for a in dir(lisi_mod) if not a.startswith("_")])
for name in ["compute_simpson_index","lisi"]:
    fn = getattr(lisi_mod, name, None)
    if callable(fn): print(" lisi."+name, inspect.signature(fn))
for name in ["silhouette","silhouette_batch","ari","nmi"]:
    fn = getattr(m, name, None)
    if callable(fn): print(name, inspect.signature(fn))
    else: print(name, "not callable")
PY