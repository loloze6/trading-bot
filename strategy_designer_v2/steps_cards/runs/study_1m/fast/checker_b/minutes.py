"""Prices really had after each hour's close T, from Binance 1m candles: saves /root/d/fills.pkl {name: table at T}.
m1, m2, m5, m15: average price of that one minute after T (m1 = the minute opening at T); w5, w15: average price of the first 5, 15 minutes.
buy1 / sell1: what buyers in a hurry paid / sellers in a hurry got in minute 1. n5: trades in the first 5 minutes. Nothing traded then: NaN."""
from base import *
def coin(c):
    t, x = [], []
    for p in PAIRS[c]:
        for f in sorted(glob.glob(f"/root/d/1m/{p}-20*.npz")): z = np.load(f); t.append(z["t"] // 60000); x.append(z["x"].astype(float))
    t, x = np.concatenate(t), np.concatenate(x); g = np.full((len(IDX) * 60, 9), 0.0); i = t - int(IDX[0].value // 6e10); k = (i >= 0) & (i < len(g)); g[i[k]] = x[k]; g = g.reshape(len(IDX), 60, 9)
    v, q, tb, tq = g[..., 4], g[..., 5], g[..., 7], g[..., 8]; o = {}
    with np.errstate(all="ignore"):
        for n in (1, 2, 5, 15): o[f"m{n}"] = q[:, n - 1] / v[:, n - 1]
        for n in (5, 15): o[f"w{n}"] = q[:, :n].sum(1) / v[:, :n].sum(1)
        o["buy1"] = tq[:, 0] / tb[:, 0]; o["sell1"] = (q[:, 0] - tq[:, 0]) / (v[:, 0] - tb[:, 0]); o["n5"] = g[:, :5, 6].sum(1); o["o1"] = np.where(v[:, 0] > 0, g[:, 0, 0], np.nan)
    return o
r = Parallel(4)(delayed(coin)(c) for c in COINS); pd.to_pickle({k: pd.DataFrame({c: a[k] for c, a in zip(COINS, r)}, IDX) for k in r[0]}, D / "fills.pkl")
