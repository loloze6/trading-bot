"""The 106 effects' netted positions, small (tables/effects_positions.npz), for whoever checks rest.py's two lines.   VENV_PYTHON -W ignore price/effects_check.py
positions(): hour (stamped by its start, known at its end) x coin, in [-1, 1], rounded to 0.001; kept as changes in thousandths. `all24` = the same averaged over its last 24 hours. Here: the two lines before costs again, against rest.json.
Why this can't leak: effects.py's note; days to 2026-08-31."""
import json, sys; from pathlib import Path
import numpy as np, pandas as pd
HERE = Path(__file__).resolve().parent
def positions(): z = np.load(HERE / "tables/effects_positions.npz"); return pd.DataFrame(np.cumsum(z["change"].T.astype(int), axis=0) / 1000, pd.date_range(str(z["first"]), periods=int(z["hours"]), freq="h"), list(z["coins"]))
if __name__ == "__main__":
    sys.path[:0] = [str(HERE.parent / "cells"), str(HERE.parent)]; import build as b; px = b.r.binance("1h"); R = json.loads((HERE / "tables/rest.json").read_text())["table 1"]; p = positions()
    for n, q in (("106 effects netted", p), ("106 effects netted, averaged over 24 h", p.rolling(24, min_periods=1).mean())): _, _, g, _, f, t, m = b.fast.run(q, px); w = lambda x: float(x.div(m, axis=0).fillna(0)["2022":"2026"].sum().sum()); print(n, "before costs, bps a dollar:", round(1e4 * (w(g) - w(f)) / w(t), 2), "| rest.json", R[n]["before trading costs, bps a dollar, error"][0], "| accounts a day", round(w(t) / 1704, 3), "|", R[n]["accounts traded a day"])
