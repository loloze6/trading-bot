"""F9, part 2: the three 1h strategies (018-05, 026-03, 026-04) with the measured forecast scalar, EMULATED (the
designer's decision, 2026-12-07: an engine rerun of a 1h record takes 6 to 8 hours here). The new forecast is
min(20, k x |forecast|) with its sign, k from scalar.json (a forecast at the cap stays read as 20); the record follows
it by emulate.py (each event's position x new / old, the return by the same ratio), the method checked against the
engine on 074-01 (Sharpe 2.050 against 2.051). Steps 5 and 6 are not run on an emulated record.

  VENV_PYTHON emulated_1h.py OUT_DIR      writes OUT_DIR/<id>/chart_bars.csv.gz (too large to commit: 1h records)
"""
import gzip, json, sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from emulate import emulate  # noqa: E402
from measure import BOOKS, record  # noqa: E402

out = Path(sys.argv[1]).resolve()
sc = json.loads((HERE / "scalar.json").read_text())
for key in BOOKS:
    rid = key.split("__", 1)[1]
    if not rid.endswith("_1h"):
        continue
    k = sc[rid]["k"]
    d = pd.read_csv(record(key) / "chart_bars.csv.gz", usecols=["coin", "timestamp", "forecast"])
    d["new"] = np.sign(d.forecast) * np.minimum(20.0, k * d.forecast.abs())
    new = {c: g.drop_duplicates("timestamp").set_index("timestamp").new for c, g in d.groupby("coin")}
    e = emulate(record(key), new)
    dest = out / rid
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "chart_bars.csv.gz").write_bytes(gzip.compress(e.to_csv(index=False).encode(), mtime=0))
    print(rid[:40], "k", k, len(e), flush=True)
