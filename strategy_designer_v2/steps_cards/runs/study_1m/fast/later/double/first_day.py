"""Seventh look of RUN.md: what follows the first large day.   VENV_PYTHON -W ignore later/double/first_day.py   -> later/double/tables/first_day.json
Why this can't leak: the day is known at its close; what is counted starts there; the month's coins are chosen before the month."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H.parent / "held")]; import held as h
PC, PV, SC, SV, F = h.tables(); D1 = pd.Timedelta("1D"); B = "BTCUSDT"; I = {}
for m in pd.date_range("2018-09-01", "2026-08-01", freq="MS"):
    C, V = (SC, SV) if m.year <= 2021 else (PC, PV); d = m - D1; v = V[d - 89 * D1:d].sum(); L = [p for p in v.sort_values(ascending=False).index if pd.notna(C.at[d - 89 * D1, p]) and pd.notna(C.at[d, p]) and p != B][:59]; W = C.loc[:, L + [B]].ffill()
    for t in pd.date_range(m, m + pd.offsets.MonthEnd(0)):
        o = {"part": float((W.loc[t, L] / W.loc[t - D1, L] - 1 >= .1).mean()), "that day": float((W.loc[t, L] / W.loc[t - D1, L] - 1).mean())}
        for k in (5, 10, 20):
            if t + k * D1 <= h.END: g = W.loc[t + k * D1] / W.loc[t] - 1; o[f"coins {k}"] = float(g[L].mean()); o[f"BTC {k}"] = float(g[B])
        I[t] = o
X = pd.DataFrame(I).T; big = X.part >= .25; one = big & (big.shift(1).rolling(20, min_periods=1).sum().fillna(0) == 0); E = X[one]; K = [c for c in X if c.split()[-1] in ("5", "10", "20")]; out = {"cases": {str(t.date()): {c: round(100 * v, 1) for c, v in r.items()} for t, r in E.iterrows()}}; print((100 * E).round(1).to_string())
for n, a in (("2018-21", E.index.year <= 2021), ("2022-26", E.index.year > 2021), ("all", E.index.year > 0)):
    e = E[a]; base = X[K].groupby(X.index.year).mean(); x = e[K] - base.loc[e.index.year].set_axis(e.index); out[n] = {c: f"{100 * e[c].mean():.1f}; beside the year's average {100 * x[c].mean():.1f} ({100 * x[c].std() / x[c].notna().sum() ** .5:.1f}); above 0: {int((e[c] > 0).sum())} of {int(e[c].notna().sum())}" for c in K}; print("\n" + n, len(e)); [print("  ", c, "|", v) for c, v in out[n].items()]
(H / "tables/first_day.json").write_text(json.dumps(out, indent=1) + "\n")
