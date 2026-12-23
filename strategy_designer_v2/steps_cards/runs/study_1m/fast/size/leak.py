"""Lookahead test: every minute after a moment is changed; states, levels and trades closed before it must not move.   VENV_PYTHON leak.py"""
import numpy as np, pandas as pd, minutes, orders, states, fast
L = states.limit(); z = pd.Timestamp("2020-03-11 09:17"); J = {k: j for k, j in states.J.items() if "calm" in k or "against" in k}; load = minutes.load
for c in ("ETH", "LTC", "ATOM"):
    def changed(x, kind="spot", **k):
        t0, M = load(x, kind); i = int((z - t0) / pd.Timedelta("1min")); f = np.exp(np.cumsum(np.random.default_rng(1).normal(0, .003, len(M["close"]) - i))); return t0, {a: np.r_[v[:i], v[i:] * f] for a, v in M.items()}
    a = states.coin((c, J, 0, L)); minutes.load = changed; b = states.coin((c, J, 0, L)); minutes.load = load; i = (z - a[1][next(iter(J))][0]) / pd.Timedelta("1min"); n = moved = 0
    for k in J:
        x, y = a[1][k][1], b[1][k][1]; p, q = x[x[:, 1] < i - 1], y[y[:, 1] < i - 1]; assert p.shape == q.shape and np.array_equal(p, q), (c, k); n += len(p); moved += not np.array_equal(x, y)
    print(c, n, "trades closed before the change: identical; rules whose later trades moved:", moved, "of", len(J))
# the limits of calm: another future, same past
R = pd.DataFrame({c: states.ratio(c) for c in ("ETH", "LTC")}); Q = R.copy(); Q[z.ceil("h"):] *= 3; assert states.limits(R, .2)[:z].equals(states.limits(Q, .2)[:z]); print("limits before the change: identical")
