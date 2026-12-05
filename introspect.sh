. ~/research/venv/bin/activate
python - <<'PY'
import inspect
from scib import metrics as m
for f in ["lisi","silhouette","silhouette_batch","ari"]:
    fn = getattr(m, f, None)
    print(f, "->", inspect.signature(fn) if fn else "MISSING")
import scvi, torch
print("scvi", scvi.__version__, "| torch", torch.__version__, "| cuda", torch.cuda.is_available())
PY