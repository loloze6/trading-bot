"""The proof of the D2/D5 change on the engine's own files (record: runs/NIGHT_20261218_DATA_MECHANISM_RUN.md).

  VENV_PYTHON -I .../proof_same_files_d2.py BASE_TREE NEW_TREE OUT

(1) The night before's proof (runs/night_20261217/data_map/proof_same_files.py, unchanged): 4 v8 strategies that read
no feed x 2 windows, step 4's call in both trees, every file compared; expected: same files (only the run's ids and
times apart). (2) A strategy reading funding (runs/night_20261217/data_map/reads_funding_1d.json) on BTC, daily and
hourly bars, windows 2021-01 (stand-in rows) and 2026-01 (Kraken's own), in both trees: its bars.csv's funding column
and its trades compared, the bars that differ counted. Writes OUT/proof_d2.json (and OUT/proof.json for part 1).

Why this cannot leak: it runs finished configs on dates already used; no decision reads its output.
"""
import json, sys
from pathlib import Path
import pandas as pd
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "night_20261217" / "data_map"))
import proof_same_files as p   # noqa: E402

base, new, out = (Path(x).resolve() for x in sys.argv[1:4])
p.main.__globals__["sys"].argv = ["x", str(base), str(new), str(out)]
p.main()
cfg = HERE.parents[1] / "night_20261217" / "data_map" / "reads_funding_1d.json"
p.WINDOWS = [{"label": "2021-01", "test": {"start": "2021-01-01", "end": "2021-04-30"}},
             {"label": "2026-01", "test": {"start": "2026-01-01", "end": "2026-04-30"}}]
res = {}
for bar in ("1d", "1h"):
    for tree, tag in ((base, "before"), (new, "after")):
        p.run(sys.executable, tree, cfg, "BTCUSD", bar, out / f"funding_{bar}" / tag)
    rep = {}
    for tag in ("before", "after"):
        runs = sorted((out / f"funding_{bar}" / tag / "out" / "results").glob("*/bars.csv"))
        rep[tag] = runs
    case = {}
    for a, b in zip(rep["before"], rep["after"]):
        x, y = pd.read_csv(a), pd.read_csv(b)
        fa, fb = x["funding_rate"], y["funding_rate"]
        same = ((fa == fb) | (fa.isna() & fb.isna()))
        ta = json.loads((a.parent / "trades.json").read_text()); tb = json.loads((b.parent / "trades.json").read_text())
        win = str(x["timestamp"].iloc[0])[:7]
        case[win] = {"bars": len(x), "funding_equal": int(same.sum()), "funding_differ": int((~same).sum()),
                     "differ_at": x.loc[~same, "timestamp"].astype(str).tolist()[:10],
                     "forecast_equal": int((x["forecast"] == y["forecast"]).sum()),
                     "trades_before": len(ta if isinstance(ta, list) else ta.get("trades", [])),
                     "trades_after": len(tb if isinstance(tb, list) else tb.get("trades", [])),
                     "bars_csv_identical": a.read_bytes() == b.read_bytes()}
    res[bar] = case
    print(bar, json.dumps(case), flush=True)
(out / "proof_d2.json").write_text(json.dumps(res, indent=1))
