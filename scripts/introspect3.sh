. ~/research/venv/bin/activate
python - <<'PY'
import inspect
from scib import metrics as m
for name in ["ilisi_graph","clisi_graph","kBET","graph_connectivity"]:
    fn = getattr(m, name, None)
    print(name, inspect.signature(fn) if callable(fn) else type(fn))
PY