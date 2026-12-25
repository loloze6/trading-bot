"""Dig 22 `own_part`: proofs on the real tables before the reading; signals and forecasts only, no link is computed.   VENV_PYTHON -W ignore own_part/prove.py   -> prove.json
b  everything made again from data that end 2021-06-30, 2023-06-30, 2025-06-30: the rows (61 signals, b, s) to that day and the forecasts of the quarter that ends there (h = 5) must be the same: difference 0
d  coins exchanged for another number of coins, and names given to another coin: the daily moves around the date, printed
e  share of coin-days with each family, by year; b and s: lowest, middle, highest
Why this can't leak: it checks that nothing does."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
sys.path.insert(0, str(Path(__file__).resolve().parent)); import build as B, teach as K, exchanges as EX; from test import cut
D = B.load(); T = pd.read_pickle(B.O / "rows.pkl"); J = {}; f = [c for c in T if ": " in c] + ["b", "s"]
for z in ("2021-06-30", "2023-06-30", "2025-06-30"):
    k = lambda x: x[x.index <= z]; Dc = cut(D, z); Dc["hour"] = k(D["hour"]); C = B.rows(Dc, B.lists(Dc)); i = ["day", "pair", "kind"]; a, c = T[T.day <= z].set_index(i).sort_index(), C.set_index(i).sort_index(); same = a.index.equals(c.index); gap = float(np.nanmax(np.abs(a[f].astype(float).to_numpy() - c[f].astype(float).to_numpy()))) if same else None; holes = bool((a[f].isna().to_numpy() == c[f].isna().to_numpy()).all()) if same else None
    q = pd.DatetimeIndex([pd.Timestamp(z) + pd.Timedelta("1D") - pd.DateOffset(months=3), pd.Timestamp(z) + pd.Timedelta("1D")]); s1, s2 = (pd.Series(K.walk(x, 5, quarters=q)[0], pd.MultiIndex.from_frame(x[i])).dropna().sort_index() for x in (T, C)); J[z] = {"rows": len(c), "same rows": same, "largest gap of signals, b, s": gap, "same holes": holes, "forecasts": len(s2), "largest gap of forecasts": float((s1 - s2).abs().max()), "signals missing everywhere": [n for n in f if c.loc[(pd.Timestamp(z) - pd.Timedelta("30D")):, n].isna().all()]}; print(z, J[z], flush=True)
for kind in ("spot", "perp"):
    x = D[kind]["close"]
    for c, d in {**{c: d for c, (d, _) in EX.EXCHANGED[kind].items()}, **EX.RENAMED[kind]}.items():
        for n in (c, c[:-4] + "OLDUSDT"):
            if n in x: r = x[n].dropna().pct_change(); r = r[(r.index >= pd.Timestamp(d) - pd.Timedelta("4D")) & (r.index <= pd.Timestamp(d) + pd.Timedelta("4D"))]; print(kind, n, d, "in a list:", n in set(T.pair[T.kind == kind]), {str(k.date())[5:]: round(100 * float(v), 1) for k, v in r.items()})
J["b, s: lowest, middle, highest"] = {c: [round(float(v), 4) for v in T[c].quantile([0, .01, .5, .99, 1])] for c in ("b", "s")}; print(J["b, s: lowest, middle, highest"]); (B.H / "prove.json").write_text(json.dumps(J, indent=1) + "\n"); assert all(v["same rows"] and v["largest gap of signals, b, s"] < 1e-9 and v["same holes"] and v["largest gap of forecasts"] < 1e-9 for k, v in J.items() if k[0] == "2")
