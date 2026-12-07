"""F9: what the rule "standardise over the bars the strategy speaks" would change on the other v8 strategies, estimated
from their records alone (their components' raw values are not kept): each recorded forecast re-standardised over its
own past speaking bars, i.e. 10 x forecast / mean |forecast| over the last 60 speaking bars before it (20 needed), capped
at 20. Exact for a forecast that is one component with a scale that moves slowly; an estimate otherwise (the record's
cap at 20 is kept in the input). Checked on 074-01 and 092-01 against rules.py's exact "speaking10".

  VENV_PYTHON elsewhere.py      writes elsewhere.json here
"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from measure import BOOKS, record  # noqa: E402
from rules import scaled, stats  # noqa: E402

out = {}
for k in BOOKS:
    d = pd.read_csv(record(k) / "chart_bars.csv.gz", usecols=["coin", "timestamp", "forecast"])
    d = d.sort_values(["coin", "timestamp"]).drop_duplicates(["coin", "timestamp"])
    now, new = [], []
    for _, g in d.groupby("coin"):
        f = g.forecast.fillna(0).to_numpy(float)
        on = np.abs(f) > 1e-9
        s = scaled(f, on, 10.0)
        keep = on & (np.abs(s) > 1e-9)                  # the same bars on both sides (past the warm-up)
        now.append(f[keep]); new.append(s[keep])
    out[k.split("__", 1)[1]] = {"today": stats(np.concatenate(now)), "speaking10_estimate": stats(np.concatenate(new))}
(HERE / "elsewhere.json").write_text(json.dumps(out, indent=1) + "\n")
for k, v in out.items():
    print(k[:40].ljust(40), v["today"]["mean_abs"], v["today"]["share_at_cap"], "->", v["speaking10_estimate"]["mean_abs"],
          v["speaking10_estimate"]["share_at_cap"], v["today"]["bars"])
