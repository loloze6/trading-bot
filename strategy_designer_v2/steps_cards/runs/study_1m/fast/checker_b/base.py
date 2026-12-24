"""Checker B, own rebuild of learning_trees_4h from its words alone (the author's code and fast.py not opened).

Rules, written before any result (2026-12-24, 00:20 Paris):
- Binance spot 1h candles (fetch.py), 20 coins, 2017-08 to 2021-12-31. A row is labelled by the hour's CLOSE, T.
- signals(): 41 numbers known at T. Teaching rows for a quarter starting at Q: T + 4 h <= Q. Never a row of the test.
- size model on |next 4 h log move| / usual hourly move; way model on move / size said (cut at +-5).
- expected = size x way. In at |expected| > 19 bps, out when its sign turns (turned round only past 19 bps the other way).
- position decided at T, earns close T -> close T+1 (late=k: k hours later). Money 1/n a coin, n = coins with a price then.
- cost 9.5 bps on each change of position; funding from Kraken Futures' own file where it exists.
- t = Sharpe x sqrt(years) on days; also t by week.
Why this can't leak: rolling windows end at T; no scale, cut or coin list is taken on the whole; days after 2021 are not on disk.
"""
import glob, sys, numpy as np, pandas as pd, lightgbm as lgb
from pathlib import Path
from joblib import Parallel, delayed
D = Path("/root/d"); LOCAL = Path("/home/user/trading-bot/trading-bot/local_data")
COINS = "BTC LTC XRP BCH ETH ADA ATOM ALGO TRX DOT AVAX NEAR ZEC XMR CRV AAVE INJ FIL GRT DOGE".split()
PAIRS = {c: [c + "USDT"] for c in COINS}; PAIRS["BCH"] = ["BCCUSDT", "BCHABCUSDT", "BCHUSDT"]
IDX = pd.date_range("2017-08-17 05:00", "2022-01-01 00:00", freq="h"); TEST = pd.Timestamp("2018-04-01")
F = ["o", "h", "l", "c", "v", "q", "n", "tb", "tq"]
def candles():
    out = {f: pd.DataFrame(np.nan, IDX, COINS) for f in F}
    for c in COINS:
        for p in PAIRS[c]:
            for f in sorted(glob.glob(f"/root/d/1h/{p}-20*.npz")):
                z = np.load(f); t = pd.to_datetime(z["t"], unit="ms").floor("h") + pd.Timedelta(hours=1)
                for j, k in enumerate(F): out[k].loc[t[t <= IDX[-1]], c] = z["x"][t <= IDX[-1], j]
    return out
def signals(P):
    c = P["c"].ffill(limit=6); lc = np.log(c); r = lc.diff(); usual = r.rolling(720, min_periods=240).std(); X = {}
    mv = lambda n: lc.diff(n) / (usual * np.sqrt(n))
    for n in (1, 2, 3, 4, 6, 8, 12, 24, 48, 72, 168, 336, 720): X[f"m{n}"] = mv(n)
    for n in (6, 24, 72, 168): X[f"s{n}"] = r.rolling(n, min_periods=n // 2).std() / usual
    for n in (24, 168, 720):
        hi, lo = P["h"].rolling(n, min_periods=n // 2).max(), P["l"].rolling(n, min_periods=n // 2).min(); X[f"p{n}"] = (c - lo) / (hi - lo)
    vu = P["q"].rolling(720, min_periods=240).mean()
    for n in (1, 6, 24): X[f"v{n}"] = np.log(P["q"].rolling(n, min_periods=1).mean() / vu + 1e-6)
    X["tk1"] = P["tq"] / P["q"]; X["tk24"] = P["tq"].rolling(24, min_periods=12).sum() / P["q"].rolling(24, min_periods=12).sum()
    X["tsz"] = np.log((P["q"] / P["n"]) / (P["q"].rolling(720, min_periods=240).sum() / P["n"].rolling(720, min_periods=240).sum()))
    X["rng"] = np.log(P["h"] / P["l"]) / usual; X["loc"] = (P["c"] - P["l"]) / (P["h"] - P["l"])
    one = pd.DataFrame(1.0, IDX, COINS)
    for n in (1, 4, 24, 168): X[f"b{n}"] = one.mul(mv(n)["BTC"], axis=0)
    for n in (1, 4, 24): X[f"a{n}"] = one.mul(mv(n).mean(axis=1), axis=0)
    for n in (1, 4, 24, 168): X[f"x{n}"] = mv(n).sub(mv(n).mean(axis=1), axis=0)
    X["hour"] = one.mul(IDX.hour, axis=0); X["day"] = one.mul(IDX.dayofweek, axis=0)
    ok = P["c"].notna() & usual.notna() & (P["n"] > 0)
    return X, usual, ok, lc
QS = [q for q in pd.date_range(TEST, "2021-10-01", freq="QS")]
def _quarter(q, X, y, u, t, h, kw, Z=None):
    tr = (t <= q - pd.Timedelta(hours=h)) & np.isfinite(y); te = (t >= q) & (t < q + pd.offsets.QuarterBegin(startingMonth=1))
    par = dict(objective="l2", learning_rate=0.03, num_leaves=15, min_data_in_leaf=1000, feature_fraction=0.5, bagging_fraction=0.7, bagging_freq=1, verbose=-1, num_threads=1, seed=1) | kw
    s = lgb.train(par, lgb.Dataset(X[tr], np.abs(y[tr]) / u[tr]), 200); sz = np.maximum(s.predict(X), 0.05) * u if False else None
    f = lambda m: np.maximum(s.predict(X[m]), 0.05) * u[m]
    w = lgb.train(par, lgb.Dataset(X[tr], np.clip(y[tr] / f(tr), -5, 5)), 200); S = f(te)
    return np.flatnonzero(te), S, w.predict(X[te])
def teach(X, usual, ok, lc, h=4, y=None, wait=0, **kw):
    """Two tables, size said and way said, from walk-forward pairs of models. y: other outcomes to teach on (shuffles)."""
    y = (lc.shift(-h) - lc) if y is None else y; m = ok.to_numpy(); it, ic = np.nonzero(m); t = IDX[it]
    A = np.column_stack([v.to_numpy()[m] for v in X.values()]).astype("float32"); Y = y.to_numpy()[m]; U = usual.to_numpy()[m]
    size = pd.DataFrame(np.nan, IDX, COINS); way = size.copy(); a, b = size.to_numpy().copy(), way.to_numpy().copy()
    for k, S, W in Parallel(4, mmap_mode="r")(delayed(_quarter)(q, A, Y, U, t, h + wait, kw) for q in QS): a[it[k], ic[k]] = S; b[it[k], ic[k]] = W
    return pd.DataFrame(a, IDX, COINS), pd.DataFrame(b, IDX, COINS)
def hold(e, enter=0.0019):
    """Position after each close: in past `enter`, out when the sign turns. A missing expected keeps the position."""
    e = e.to_numpy(); p = np.zeros(e.shape); cur = np.zeros(e.shape[1])
    for i in range(len(e)):
        x = e[i]; k = np.isfinite(x); cur = np.where(k & (x * cur < 0), 0, cur); cur = np.where(k & (np.abs(x) > enter), np.sign(x), cur); p[i] = cur
    return pd.DataFrame(p, IDX, COINS)
def funding():
    f = pd.DataFrame(0.0, IDX, COINS)
    for c in COINS:
        d = pd.read_csv(LOCAL / f"krakenfutures_{c}USD_funding_1h.csv", index_col=0, parse_dates=True); d = d[d.index < "2022-01-01"].funding_rate
        d.index = d.index.floor("h"); f[c] = d.groupby(level=0).last().reindex(IDX, method="ffill", tolerance=pd.Timedelta(hours=7)).fillna(0)   # rates are per hour, a row every 8 h
    return f
def score(pos, ret, live, cost=9.5e-4, late=0, fund=None):
    """ret[T] = simple return close T-1 -> T. Returns the daily series and a dict."""
    n = live.sum(axis=1).replace(0, np.nan).ffill().shift(1)     # hours Binance was closed keep the count (corrected 2026-12-24: they counted 1 coin, so the hour after weighed up to 20 times too much)
    w = pos.shift(1 + late).fillna(0).div(n, axis=0).fillna(0); r = ret.fillna(0)
    gross = (w * r).sum(axis=1); turn = w.diff().abs().sum(axis=1); net = gross - turn * cost - (0 if fund is None else (w * fund).sum(axis=1))
    k = IDX > TEST; day = net[k].groupby((IDX[k] - pd.Timedelta(hours=1)).normalize()).sum(); g, u = gross[k].sum(), turn[k].sum()
    sh = lambda x, n: x.mean() / x.std() * np.sqrt(n); wk = day.resample("W").sum()
    return day, dict(sharpe=round(sh(day, 365.25), 2), t=round(sh(day, len(day)), 1), t_week=round(sh(wk, len(wk)), 1), gross_bps=round(g / u * 1e4, 1), trades_day=round((pos.diff().abs().sum(axis=1)[k].sum() / len(day)), 1),
        years={int(y): round(sh(x, 365.25), 2) for y, x in day.groupby(day.index.year)})
