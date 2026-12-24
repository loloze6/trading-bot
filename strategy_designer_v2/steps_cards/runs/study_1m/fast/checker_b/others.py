"""Coins never taught nor chosen: 171 other Binance pairs to 2021, the dead included. The models are taught on our 20 only; the others' signals are made the same way
(BTC's and the average coin's moves: our 20's). Closes, 9.5 bps, no funding. A coin counts while its usual hour trades 20,000 dollars or more (known at T), beside all.
Expected before: if the candidate is a fit to 20 coins that survived, nothing is left here."""
import base; from base import *
mine = list(COINS); names = sorted({Path(f).name[:-12] for f in glob.glob("/root/d/1h_others/*.npz")}); P = candles(); X, u, ok, lc = signals(P)
base.COINS[:] = names; base.PAIRS = {c: [c] for c in names}; src = base.candles.__code__
def load():
    out = {f: np.full((len(IDX), len(names)), np.nan) for f in F}
    for j, c in enumerate(names):
        for f in sorted(glob.glob(f"/root/d/1h_others/{c}-20*.npz")):
            z = np.load(f); i = IDX.get_indexer(pd.to_datetime(z["t"], unit="ms").floor("h") + pd.Timedelta(hours=1)); k = i >= 0
            for a, n in enumerate(F): out[n][i[k], j] = z["x"][k, a]
    return {n: pd.DataFrame(v, IDX, names) for n, v in out.items()}
O = load()
if "BTC" not in names: O2 = {k: pd.concat([v, P[k][["BTC"]]], axis=1) for k, v in O.items()}; base.COINS[:] = names + ["BTC"]
Z, uz, okz, lz = signals(O2); drop = lambda t: t.drop(columns="BTC"); Z = {k: drop(v) for k, v in Z.items()}; uz, okz = drop(uz), drop(okz)
for n in (1, 4, 24): a = X[f"a{n}"]["ETH"]; Z[f"a{n}"] = pd.DataFrame(1.0, IDX, names).mul(a, axis=0)
for n in (1, 4, 24, 168): own = Z[f"m{n}"]; avg = X[f"m{n}"].mean(axis=1); Z[f"x{n}"] = own.sub(avg, axis=0)
def run(q):
    m = ok.to_numpy(); it, ic = np.nonzero(m); y = (lc.shift(-4) - lc).to_numpy()[m]; t = IDX[it]; tr = (t <= q - pd.Timedelta(hours=4)) & np.isfinite(y); A = np.column_stack([v.to_numpy()[m][tr] for v in X.values()]).astype("float32"); y = y[tr]; U = u.to_numpy()[m][tr]
    par = dict(objective="l2", learning_rate=0.03, num_leaves=15, min_data_in_leaf=1000, feature_fraction=0.5, bagging_fraction=0.7, bagging_freq=1, verbose=-1, num_threads=1, seed=1)
    s = lgb.train(par, lgb.Dataset(A, np.abs(y) / U), 200); w = lgb.train(par, lgb.Dataset(A, np.clip(y / (np.maximum(s.predict(A), .05) * U), -5, 5)), 200)
    te = (IDX >= q) & (IDX < q + pd.DateOffset(months=3)); mm = okz.to_numpy() & te[:, None]; i, j = np.nonzero(mm); B = np.column_stack([Z[k].to_numpy()[mm] for k in X]).astype("float32")
    return i, j, np.maximum(s.predict(B), .05) * uz.to_numpy()[mm] * w.predict(B)
e = np.full((len(IDX), len(names)), np.nan)
for i, j, v in Parallel(3)(delayed(run)(q) for q in QS): e[i, j] = v
base.COINS[:] = names; e = pd.DataFrame(e, IDX, names); pd.to_pickle((e, O["c"], O["q"]), D / "others.pkl"); pos = hold(e); ret = O["c"].ffill(limit=6).pct_change(fill_method=None).clip(-.9, 3); usd = O["q"].rolling(720, min_periods=240).median()
for name, lim in (("all", 0), ("20,000 dollars an hour", 2e4), ("100,000 dollars an hour", 1e5)):
    lv = O["c"].notna() & (usd >= lim); p = pos.where(lv, 0); print(name, "coins", int(lv.any().sum()), "on average", round(lv.sum(axis=1)[IDX > TEST].mean(), 1), [score(p, ret, lv, late=l)[1] for l in (0, 1)], flush=True)
last = O["c"].apply(lambda c: c.last_valid_index()); dead = last[last < "2021-12-01"].index; lv = O["c"].notna() & (usd >= 2e4); print("dead before 2021-12 only", len(dead), score(pos[dead].where(lv[dead], 0), ret[dead], lv[dead])[1])
