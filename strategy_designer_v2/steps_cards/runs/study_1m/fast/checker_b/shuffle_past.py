"""Doubt 4, second look. shuffle.py's three draws were all a little above 0 before costs (0.7, 0.4, 0.9): its weeks came from the whole sample, so the later rise was taught early.
Here each quarter's teaching shuffles only the weeks BEFORE it. Expected if the chain is clean: around 0 before costs, either side; what is left is each draw's lasting lean (always long).
Third look (six draws gave 0, 1.5, 1.4, 0, 0.5, 0.5: not around 0): whole weeks keep the hour and the weekday, so the clock's signals still tell something true.
"noclock": without hour and day. "odd": blocks of 173 hours, which break the clock. If that is the reason, both fall around 0; if not, something leaks.
Fourth look (means 0.45 and 0.33: the clock is only a part). A random shuffle leaves about one week at its place and some beside it: true teaching. "far": the outcomes turned round
in one piece, by a number of hours drawn at least 5 weeks from either end, not whole weeks; "farmean": the same, the outcomes' own past average taken out (no lasting way is taught).
Expected, written before: if the chain is clean, "farmean" is around 0 on 12 draws (spread of one draw about 0.5, of the average about 0.15). If it stays above 0.3, something leaks.
  VENV_PYTHON shuffle_past.py DRAW [noclock|odd|far|farmean]"""
from base import *
P = candles(); X, usual, ok, lc = signals(P); live = P["c"].notna(); ret = P["c"].ffill(limit=6).pct_change(fill_method=None); z = ((lc.shift(-4) - lc) / usual).to_numpy(); us = usual.to_numpy(); mm = ok.to_numpy(); how = sys.argv[2] if len(sys.argv) > 2 else "weeks"; X = {k: v for k, v in X.items() if how != "noclock" or k not in ("hour", "day")}; B = np.stack([v.to_numpy("float32") for v in X.values()], -1); draw = int(sys.argv[1])
def run(q):
    last = IDX.get_loc(q) - 4; W = 173 if how == "odd" else 168; m = last // W; o = np.random.default_rng([draw, q.value // 10**9]).permutation(m); idx = (o[:, None] * W + np.arange(W)).ravel(); y = z[:m * W][idx]; 
    if how.startswith("far"): N = m * W; g = np.random.default_rng([draw, q.value // 10**9]); off = int(g.integers(840, N - 840)); off += off % 168 == 0; y = np.roll(z[:N], off, axis=0)
    k = mm[:m * W] & np.isfinite(y); y = y - (y[k].mean() if how == "farmean" else 0); A, y = B[:m * W][k], y[k]
    par = dict(learning_rate=.03, num_leaves=15, min_data_in_leaf=1000, feature_fraction=.5, bagging_fraction=.7, bagging_freq=1, verbose=-1, num_threads=1, seed=1)
    s = lgb.train(par, lgb.Dataset(A, np.abs(y)), 200); w = lgb.train(par, lgb.Dataset(A, np.clip(y / np.maximum(s.predict(A), .05), -5, 5)), 200)
    te = mm & ((IDX >= q) & (IDX < q + pd.DateOffset(months=3)))[:, None]; return te, np.maximum(s.predict(B[te]), .05) * us[te] * w.predict(B[te])
e = np.full(mm.shape, np.nan)
for te, v in Parallel(2)(delayed(run)(q) for q in QS): e[te] = v
p = hold(pd.DataFrame(e, IDX, COINS)); a, b = score(p, ret, live)[1], score(p, ret, live, cost=0)[1]; lean = p.where(live).mean(axis=1); rest = p.where(live).sub(lean.rolling(720, min_periods=1).mean(), axis=0).fillna(0)
print(how, "draw", draw, "after costs", a["sharpe"], "before", b["sharpe"], "gross bps", b["gross_bps"], "average lean", round(lean[IDX > TEST].mean(), 2), "before costs without its 30-day lean", score(rest, ret, live, cost=0)[1]["sharpe"], flush=True)
