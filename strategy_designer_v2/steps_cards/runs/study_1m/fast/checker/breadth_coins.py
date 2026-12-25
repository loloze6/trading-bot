"""Dig 21: the coin side of the count on my own data (Binance perpetuals, my lists of the time), the figure on which the stop rule turns. Author: 100 coins, common move out: 72, 73, 58, 51, 60 for 2022 to 2026; in: 2.4, 4.0, 3.1, 2.1, 4.4.
  CACHE=DIR VENV_PYTHON -W ignore breadth_coins.py -> breadth_coins.json
The 100 most traded of January's list (places 1 to 100 by the 90 days before), 95 % of the year's days asked; each day's average taken out with each coin's own slope on it; N^2 / sum of (link on half of the weeks x link on the other half), 40 cuts by whole WEEKS (theirs: by days).
Why this can't leak: finished years, only counted; no day after 2026-08-31."""
import json, os; import numpy as np, pandas as pd; from pathlib import Path
X = pd.read_pickle(Path(os.environ["CACHE"]) / "opp_raw.pkl")["close"]; X.loc[:"2023-02-21", "BNX"] *= .01; L = pd.read_csv("opposites_lists.csv.gz"); M = X.pct_change(fill_method=None)[:"2026-08-31"]; r = np.random.default_rng(3); O = {}
def K(Y, out, n=40):
    A = Y.to_numpy(float); w = np.arange(len(A)) // 7; N = A.shape[1]; A = np.nan_to_num(A - np.nanmean(A, 0)); m = A.mean(1); A = A - np.outer(m, A.T @ m / (m @ m)) if out else A; V = []
    for _ in range(n): h = r.permutation(w.max() + 1)[: (w.max() + 1) // 2]; i = np.isin(w, h); a, b = np.corrcoef(A[i].T), np.corrcoef(A[~i].T); o = ~np.eye(N, dtype=bool); V.append(N + (a[o] * b[o]).sum())
    return N ** 2 / np.mean(V)
for y in range(2022, 2027):
    for places in ((1, 100), (1, 200)):
        g = L[(L.month == f"{y}-01-01") & L.place.between(*places)].coin; Y = M.loc[str(y), g]; Y = Y.loc[:, Y.notna().mean() >= .95]; O[f"{y}, places {places[0]} to {places[1]}"] = {"coins": Y.shape[1], "out": round(K(Y, True), 1), "in": round(K(Y, False), 1), "out, capped at 3 swings": round(K((Y / Y.rolling(60, min_periods=20).std().shift(1)).clip(-3, 3).iloc[20:], True), 1)}
[print(k, v) for k, v in O.items()]; Path("breadth_coins.json").write_text(json.dumps(O, indent=1) + "\n")
