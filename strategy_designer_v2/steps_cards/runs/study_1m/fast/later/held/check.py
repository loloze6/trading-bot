"""The plain book a second way (month by month, numpy, no function of held.py), and what is left of the books once the market is taken out.   VENV_PYTHON -W ignore later/held/check.py   -> later/held/tables/check.json
Why this can't leak: descriptions of a finished book; the list of a month uses the 90 days before it."""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
H = Path(__file__).resolve().parent; sys.path[:0] = [str(H)]; from held import NOT, base; x = pd.read_pickle("/root/later/perp.pkl"); F = pd.read_pickle("/root/later/funding.pkl"); D1 = pd.Timedelta("1D"); C, V = x["close"], x["value"]; b = "BTCUSDT"; out, M = {}, {}
for nm, lo, hi in (("the 60", 0, 60), ("places 101 to 160", 100, 160)):
    rows = {}
    for m in pd.date_range("2022-01-01", "2026-08-01", freq="MS"):
        e = m + pd.offsets.MonthEnd(0); w = C.loc[m - 90 * D1:m - D1]; ok = [p for p in C if base(p) not in NOT and not np.isnan(w[p].iloc[-1]) and C[p].first_valid_index() <= m - 90 * D1]; top = V.loc[m - 90 * D1:m - D1, ok].sum().sort_values(ascending=False).index[lo:hi]; L = [p for p in top if p != b]
        if len(L) < 15: continue
        z = C.loc[m - D1:e, L + [b]].ffill(); g = z.iloc[-1] / z.iloc[0] - 1; f = (F.reindex(columns=z.columns).loc[m:e].fillna(0).to_numpy() * (z.iloc[:-1] / z.iloc[0]).to_numpy()).sum(0); f = pd.Series(f, z.columns); rows[m] = {"moves": g[b] - g[L].mean(), "funding": f[L].mean() - f[b], "btc": g[b], "avg": g[L].mean(), "middle": g[L].median()}
    q = pd.DataFrame(rows).T; M[nm] = q; out[nm] = {"moves + funding, sum of the months by year, %": {int(y): round(100 * float(v.sum()), 1) for y, v in (q.moves + q.funding).groupby(q.index.year)}, "months the middle coin was behind BTC": f"{int((q.middle < q.btc).sum())} of {len(q)}", "months the average was": f"{int((q.avg < q.btc).sum())} of {len(q)}"}
d = pd.read_csv(H / "tables/daily.csv.gz", index_col=0, parse_dates=True); r = C.pct_change(fill_method=None); S = pd.read_pickle("/root/later/spot.pkl")["close"][b].pct_change(); S0 = pd.read_pickle("/root/later/before/spot.pkl")["close"][b].pct_change(); mk = pd.concat([S0, S]).groupby(level=0).last()
for n in [c for c in d if c[0] in "12345678"] + [c for c in d if c.startswith("J2") and " 2 q" not in c]:
    y = d[n].dropna(); y = y[y.ne(0).cumsum() > 0]; X = np.c_[np.ones(len(y)), mk.reindex(y.index).fillna(0)]; k, *_ = np.linalg.lstsq(X, y.to_numpy(), rcond=None); e = y.to_numpy() - X @ k; se = (e @ e / (len(y) - 2) * np.linalg.inv(X.T @ X)[0, 0]) ** .5; out["BTC's days taken out: " + n] = {"moves with BTC": round(k[1], 2), "left, % a year": round(36500 * k[0], 1), "t": round(k[0] / se, 2)}
j = pd.read_csv(H / "tables/daily.csv.gz", index_col=0, parse_dates=True)["1 BTC / the 59, month"]; out["held.py, sum of the days by year, %"] = {int(y): round(100 * float(v.sum()), 1) for y, v in j.groupby(j.index.year)}
for k, v in out.items(): print(k, v)
(H / "tables/check.json").write_text(json.dumps(out, indent=1) + "\n")
