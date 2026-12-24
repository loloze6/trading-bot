"""Dig 2, thirteenth look: what is "the rest" (four fifths of what the bot's choice of days earned to 2024, longs.py)?   VENV_PYTHON calm/rest.py   -> calm/tables/rest.csv
Written before looking. Three readings, 2018-21, 2022-24, 2025-26 and each year from 2022, bps of the account a day, errors from weeks:
 BAR: the net side of the daily, 4-hour and hourly strategies apart, each cut as in longs.py (the ten plain things of the average coin, fitted on 2018-21; the rest).
 COIN'S OWN: each coin's position written as a sum of ITS OWN plain things known at midnight (moves of 1, 3, 7, 30, 90 days, distance under its 30-day high, agitation, swing), one fit for all coins on 2018-21, summed over coins; so "ten + own" against what is left. If most of the rest goes there, the bot is plain trend coin by coin; if not, it reads something these do not hold.
 AFTER A DAY'S FALL OR RISE of the average coin: timing of the rest on days after a fall and after a rise: does it buy falls?
 9 parts x 3 periods = 27 cells: 1 by luck. A part is called the carrier if it holds more than half of the rest in both 2018-21 and 2022-24.
EXPECTED: hourly strategies carry it, by buying after falls; own things take a third."""
import warnings; warnings.filterwarnings("ignore")
import numpy as np, pandas as pd
import look5 as F
from longs import P
from look5 import ratio
from look4 import save
X, D, m, rel, at = F.pos(); n = X.groupby("day").coin.nunique(); M = m.mean(axis=1); l = np.log1p(M).cumsum(); m1 = m.abs(); Lc = np.log(D)
def plain(l, m1): return {**{f"m{k}": l - l.shift(k) for k in (1, 3, 7, 30, 90)}, "high": l - l.rolling(30, min_periods=25).max(), "ag": m1.rolling(3).mean() / m1.rolling(30, min_periods=20).mean(), "sw": m1.rolling(10).mean() / m1.rolling(90, min_periods=70).mean()}
K = pd.DataFrame({**plain(l, m1.mean(axis=1)), "up": (D > D.shift(30)).where(D.shift(30).notna()).mean(axis=1), "alike": (M ** 2).rolling(5).mean() / (m ** 2).mean(axis=1).rolling(5).mean()}).shift(1)["2018-09":"2026-08"].dropna()
def fit(Q, y, tr): B = np.linalg.lstsq(np.c_[np.ones(tr.sum()), Q[tr]], y[tr], rcond=None)[0]; return np.c_[np.ones(len(Q)), Q] @ B
def rank(q, tr): return q.apply(lambda c: np.searchsorted(np.sort(c[tr].to_numpy()), c.to_numpy()) / tr.sum() - .5)
tr = np.asarray(K.index < "2022"); Q = rank(K, tr).to_numpy(); s = {"all": X}; s |= {b: X[X.bar == b] for b in ("1d", "4h", "1h")}; out = {}
for k, z in s.items(): E = (100 * z.groupby("day").held.sum() / n).reindex(K.index).fillna(0); f = fit(Q, E.to_numpy(), tr); out[f"{k}: ten"] = pd.Series(f, K.index); out[f"{k}: rest"] = E - f
H = X.groupby(["day", "coin"]).held.sum().unstack().reindex(index=K.index, columns=m.columns); al = m.notna().reindex(K.index); H = H.where(H.notna() | ~al, 0); O = pd.DataFrame({k: v.shift(1).reindex(K.index).stack() for k, v in plain(Lc, m1).items()}).dropna(); O = O.join(pd.DataFrame(Q, K.index, [f"c{i}" for i in range(Q.shape[1])]), on=O.index.names[0] or "timestamp") if False else O; day = O.index.get_level_values(0); O2 = np.c_[rank(O, np.asarray(day < "2022")).to_numpy(), Q[K.index.get_indexer(day)]]; y = H.stack().reindex(O.index).fillna(0).to_numpy(); g = pd.Series(fit(O2, y, np.asarray(day < "2022")), day).groupby(level=0).sum(); E = 100 * H.sum(axis=1) / n.reindex(K.index); g = (100 * g / n.reindex(K.index)).fillna(0)
out["all: ten + the coin's own"] = g; out["all: what is left"] = E - g; r = out["all: rest"]; out["rest, after a fall"] = r.where(K.m1 < 0); out["rest, after a rise"] = r.where(K.m1 >= 0); R = []
for k, e in out.items():
    row = {"part": k}
    for p in ("2018-21", "2022-24", "2025-26", "2022", "2023", "2024", "2025", "2026"):
        a, b = P[p]; z = e[a:b]; x = ((z - z.mean()) * M.reindex(z.index)).fillna(0); u, er = ratio(100 * x, pd.Series(1., z.index), z.index.to_period("W")); row[p] = f"{u:.2f} +- {er:.2f}" if len(p) > 4 else round(u, 2)
    R.append(row)
pd.set_option("display.width", 250); save(R, "rest")
for p in ("2018-21", "2022-24", "2025-26"): a, b = P[p]; print(p, "link with the net side: ten + own", round(g[a:b].corr(E[a:b]), 2), "| ten", round(out["all: ten"][a:b].corr(E[a:b]), 2), "| rest with the day before's move", round(r[a:b].corr(K.m1[a:b], method="spearman"), 2))
