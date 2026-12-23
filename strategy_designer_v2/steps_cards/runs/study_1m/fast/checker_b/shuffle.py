"""Doubt 4: the whole chain taught on outcomes moved in time by whole weeks (one draw for all coins). Must find nothing: a Sharpe before costs around 0."""
from base import *
P = candles(); X, usual, ok, lc = signals(P); live = P["c"].notna(); ret = P["c"].ffill(limit=6).pct_change(fill_method=None); y = lc.shift(-4) - lc; what = sys.argv[1]
rng = np.random.default_rng(int(what)); W = 168; m = len(IDX) // W; order = rng.permutation(m); idx = np.concatenate([(order[:, None] * W + np.arange(W)).ravel(), np.arange(m * W, len(IDX))])
z = (y / usual).to_numpy()[idx] * usual.to_numpy(); s, w = teach(X, usual, ok, lc, y=pd.DataFrame(z, IDX, COINS)); e = s * w; p = hold(e)
print("draw", what, "past 19 bps", round(float((e.abs() > .0019).to_numpy().sum() / e.notna().to_numpy().sum()), 4), "corr", round(np.corrcoef(e.to_numpy()[(e.notna() & y.notna())], y.to_numpy()[(e.notna() & y.notna())])[0, 1], 4), "after costs", score(p, ret, live)[1], "before", score(p, ret, live, cost=0)[1]["sharpe"])
