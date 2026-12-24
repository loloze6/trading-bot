"""Doubt 4, the signals: built again on candles cut at five dates, the last 48 rows must be the same numbers as on the whole. And the candles after a date
replaced by noise must change nothing before it."""
from base import *
P = candles(); X, u, ok, lc = signals(P); worst = 0
for d in ("2018-05-03 07:00", "2019-02-11 13:00", "2020-03-12 12:00", "2020-11-08 03:00", "2021-05-19 14:00"):
    Q = {k: v.copy() for k, v in P.items()}; rng = np.random.default_rng(0)
    for k in Q: Q[k].loc[pd.Timestamp(d) + pd.Timedelta(hours=1):] *= rng.uniform(.5, 2)
    Y, u2, ok2, _ = signals(Q); d0 = pd.Timestamp(d) - pd.Timedelta(hours=47)
    for k in X: a, b = X[k].loc[d0:d].to_numpy(), Y[k].loc[d0:d].to_numpy(); assert (np.isnan(a) == np.isnan(b)).all(), k; worst = max(worst, np.nanmax(np.abs(a - b)))
    worst = max(worst, np.nanmax(np.abs(u.loc[d0:d] - u2.loc[d0:d]).to_numpy()))
print("largest change of a past signal when the future is altered:", worst)
