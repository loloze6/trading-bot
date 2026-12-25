"""Dig 22 `own_part`, on its DESIGN, before anything is taught: three doubts put in figures. No forecast is made and no signal is judged.
  CACHE=DIR VENV_PYTHON -W ignore own_design.py -> own_design.json
1 MADE-UP: is the average of each day's plain correlation the money? 100 coins, 1,700 days, outcomes in usual swings; the forecast is right a little on every coin; now and then a coin it sells jumps many swings. Compared: average of the days' correlations; the correlation of all days taken together (sum of forecast x outcome over the root of both sums of squares); the paper book's own Sharpe.
2 REAL PRICES, 2021 ONLY (no later outcome read): does 2/3 slope + 1/3 take the common move out? Coins of my list (places 1 to 100) in five groups by b known that day: what is left of the common move in each group's own part, h = 1, 5, 10. And what BITCOIN as cover leaves: slope of the own part of a low-b less high-b book, covered with BTC, on (average coin less BTC).
3 NAMES ONLY: usual own swing s (from the 90 days before) by coin-month 2021 to 2026-08: who is under 1.5 % a day. No outcome.
Why this can't leak: b and s of a day read the days to that day; outcomes read in 2021 only; no day after 2026-08-31."""
import json, os; import numpy as np, pandas as pd; from pathlib import Path
O = {}; R = np.random.default_rng(22)
for pj in (0, .0005, .001):
    V = []
    for _ in range(20):
        f = R.standard_normal((1700, 100)); y = .03 * f + R.standard_normal((1700, 100)) ; J = (R.random(f.shape) < pj * 2) & (f < 0); y = y + J * R.exponential(25, f.shape); f -= f.mean(1, keepdims=True); yc = y - y.mean(1, keepdims=True); d = (f * yc).sum(1) / np.sqrt((f ** 2).sum(1) * (yc ** 2).sum(1)); g = (f * yc).sum(1); V.append([d.mean(), g.sum() / np.sqrt((f ** 2).sum() * (yc ** 2).sum()), g.mean() / g.std() * 365 ** .5, pd.DataFrame(f.T).corrwith(pd.DataFrame(y.T), method="spearman").mean() if _ < 2 else np.nan])
    O[f"made-up, a sold coin jumps {100 * pj * 100:.0f} times in 100 days (of 100 coins)"] = dict(zip(("average of days' correlations", "all days together", "paper book's Sharpe before cost", "rank link"), np.nanmean(V, 0).round(3).tolist()))
X = pd.read_pickle(Path(os.environ["CACHE"]) / "opp_raw.pkl")["close"]; X.loc[:"2023-02-21", "BNX"] *= .01; L = pd.read_csv("opposites_lists.csv.gz", parse_dates=["month"]); L = L[L.place <= 100]; r = X.pct_change(fill_method=None)
mem = pd.DataFrame(False, X.index, X.columns)
for m, g in L.groupby("month"): mem.loc[m:m + pd.offsets.MonthEnd(0), g.coin] = True
c = r.where(mem).mean(axis=1); cv = c.rolling(120, min_periods=60).var(); rc = r.rolling(120, min_periods=60).cov(c); b = 2 / 3 * rc.div(cv, axis=0) + 1 / 3; own = r.sub(b.shift(1).mul(c, axis=0)); s = own.rolling(90, min_periods=45).std()
D = X.index[(X.index >= "2021-01-01") & (X.index <= "2021-12-20")]
for h in (1, 5, 10):
    F = X.shift(-h) / X - 1; Y = {}; W = []; Z = []
    for d in D:
        n = mem.columns[mem.loc[d] & b.loc[d].notna() & F.loc[d].notna()]; 
        if len(n) < 40: continue
        q = pd.qcut(b.loc[d, n].rank(method="first"), 5, labels=False); cm = F.loc[d, n].mean(); o = F.loc[d, n] - b.loc[d, n] * cm; bt = F.at[d, "BTC"]
        for k in range(5): Y.setdefault(k, []).append((cm, o[q == k].mean(), b.loc[d, n][q == k].mean()))
        lo, hi = q == 0, q == 4; nb = b.loc[d, n][lo].mean() - b.loc[d, n][hi].mean(); W.append((bt, cm, F.loc[d, n][lo].mean() - F.loc[d, n][hi].mean() - nb * bt / b.at[d, "BTC"], F.loc[d, n][lo].mean() - F.loc[d, n][hi].mean() - nb * cm))
    a = {k: np.array(v) for k, v in Y.items()}; w = np.array(W); A = np.column_stack([np.ones(len(w)), w[:, 1] - w[:, 0], w[:, 0]])
    O[f"2021, h {h}: by b, lowest to highest: average b, share of the common move LEFT in the own part"] = [[round(float(v[:, 2].mean()), 2), round(float(np.polyfit(v[:, 0], v[:, 1], 1)[0]), 2)] for v in a.values()]
    O[f"2021, h {h}: low b bought, high b sold: what stays per 1 of (average coin less BTC): covered with BTC; with the average coin"] = [round(float(np.linalg.lstsq(A, w[:, i], rcond=None)[0][1]), 2) for i in (2, 3)]
T = []
for m, g in L[L.month >= "2021"].groupby("month"):
    d = m - pd.Timedelta("1D"); v = s.loc[d, [x for x in g.coin if x != "BTC"]].dropna(); T += [(k, str(m)[:7], round(100 * x, 2)) for k, x in v[v < .015].items()]; O.setdefault("own swing s by month, middle, %", {})[str(m)[:7]] = round(100 * float(v.median()), 1) if m.month in (1, 7) else None
O["own swing s by month, middle, %"] = {k: v for k, v in O["own swing s by month, middle, %"].items() if v}; t = pd.DataFrame(T, columns=["coin", "month", "s"]); O["coin-months with s under 1.5 % a day: coin, months, lowest"] = [[k, len(g), float(g.s.min())] for k, g in t.groupby("coin")]
Path("own_design.json").write_text(json.dumps(O, indent=1) + "\n"); [print(k, ":", json.dumps(v)) for k, v in O.items()]
