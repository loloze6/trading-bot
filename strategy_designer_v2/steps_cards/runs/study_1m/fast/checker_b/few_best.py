"""Doubt 6, last: the chain with only the 4, then the 8 signals that weigh most in the way model of the FIRST quarter's pair (known in 2018-04: no hindsight); and other horizons (3, 6 h), rule 11."""
from base import *
P = candles(); X, usual, ok, lc = signals(P); live = P["c"].notna(); fu = funding(); px = pd.read_pickle(D / "fills.pkl")["w5"].fillna(P["c"].ffill(limit=6)); ret = px.pct_change(fill_method=None)
q = pd.Timestamp("2018-04-01"); m = ok.to_numpy() & (IDX <= q - pd.Timedelta(hours=4))[:, None]; y = ((lc.shift(-4) - lc) / usual).to_numpy()[m]; A = np.column_stack([v.to_numpy()[m] for v in X.values()]); k = np.isfinite(y)
w = lgb.train(dict(learning_rate=.03, num_leaves=15, min_data_in_leaf=1000, feature_fraction=.5, bagging_fraction=.7, bagging_freq=1, verbose=-1, num_threads=2, seed=1), lgb.Dataset(A[k], np.clip(y[k], -5, 5)), 200)
top = [list(X)[i] for i in np.argsort(-w.feature_importance("gain"))]; say = lambda n, a: print(n, score(hold(a[0] * a[1]), ret, live, fund=fu)[1], flush=True)
for n in (4, 8): say(f"best {n}: {top[:n]}", teach({k: X[k] for k in top[:n]}, usual, ok, lc))
for h in (3, 6): say(f"horizon {h} h", teach(X, usual, ok, lc, h=h))
