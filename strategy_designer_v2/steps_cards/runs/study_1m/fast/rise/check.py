"""Checks of dig 1.   VENV_PYTHON rise/check.py
1 NO LEAK: every source is spoiled after 2024-06-30 (values x 3, then emptied); the 20 signals and `hot` must not move before that hour.   2 One cell of trade.py counted again by a plain loop.   3 Tally of the trade's cells for RUN.md."""
import json
import numpy as np, pandas as pd
import observe as O, fetch as F, trade as T
S0, _, _, h0 = O.signals(); T0 = pd.Timestamp("2024-06-30"); rp, rc = pd.read_pickle, pd.read_csv
def spoil(x):
    x = x.copy()
    if isinstance(x, (pd.DataFrame, pd.Series)) and isinstance(x.index, pd.DatetimeIndex): i = x.index > T0; x = x.astype(float); x[i] = x[i] * 3; x[x.index > T0 + pd.Timedelta("60D")] = np.nan
    return x
pd.read_pickle, pd.read_csv = (lambda *a, **k: spoil(rp(*a, **k))), (lambda *a, **k: spoil(rc(*a, **k))); S1, _, _, h1 = O.signals(); pd.read_pickle, pd.read_csv = rp, rc
a, b = S0[:T0], S1[:T0]; print("1 before the hour, largest difference", float((a - b).abs().max().max()), "same gaps", bool((a.isna() == b.isna()).all().all()), "hot the same", bool((h0[:T0] == h1[:T0]).all()), "| after it, signals that moved:", int(((S0[T0:] - S1[T0:]).abs().max() > 0).sum() + 0), "of", S0.shape[1])
s, C, cost, f = T.together(T.W[24]), T.C, T.cost, pd.read_pickle(F.D / "funding.pkl"); f.index = f.index.round("h"); net = right = n = 0; k = 2025
for d in pd.date_range("2025-01-01", "2025-12-31"):
    v = s[d]
    if not abs(v) > 2 / 3: continue
    w = 1 if v > 0 else -1; i, o = d + pd.Timedelta("1h"), d + pd.Timedelta("25h"); m = np.mean([C[c][o] / C[c][i] - 1 for c in T.few[k]]); p = np.mean([f[c][(f.index > i) & (f.index <= o)].sum() for c in T.few[k]]); net += w * (m - p) - 2 * np.mean([cost[str(k)][c] for c in T.few[k]]); right += w * m > 0; n += 1
print("2 plain loop: bets", n, "right", round(100 * right / n), "net bps a dollar traded", round(1e4 * net / n / 2, 1), "| trade.py:", T.trade(s, 24, "x")["5 coins"]["2025"])
J = json.loads((O.HERE / "trade.json").read_text())["trades"]
for h in ("4", "8", "24"):
    for c in ("5 coins", "all ours"):
        X = [(int(y), v) for k, r in J.items() if k.endswith(f"|{h}") and "always" not in k for y, v in r[c].items() if v]; u = lambda key, ys: round(float(np.mean([v[key] for y, v in X if y in ys])), 1)
        print("3", h, "h", c, {n: [u("right", ys), "needed", u("needed", ys), "net", u("net bps a dollar traded", ys), "gross a bet", u("gross bps a bet", ys)] for n, ys in (("2023-24", (2023, 2024)), ("2022, 25, 26", (2022, 2025, 2026)))}, "over 0:", sum(v["% a day"] > 0 for _, v in X), "over 2 errors:", sorted(y for y, v in X if v["net bps a dollar traded"] > 2 * v["error"]), "of", len(X))
