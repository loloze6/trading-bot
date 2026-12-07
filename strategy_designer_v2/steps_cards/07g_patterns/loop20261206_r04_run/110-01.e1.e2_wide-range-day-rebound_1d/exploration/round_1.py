import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            o, h, l, c, v = b.open, b.high, b.low, b.close, b.volume
            r = c.pct_change()
            sd = r.rolling(20).std()
            b["lw"] = (np.minimum(o, c) - l) / c / sd
            b["uw"] = (h - np.maximum(o, c)) / c / sd
            b["rng"] = (h - l) / c / sd
            b["clv"] = (c - l) / (h - l).replace(0, np.nan)
            b["r1"] = r / sd
            b["r5"] = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
            b["r20"] = (c / c.shift(20) - 1) / (sd * np.sqrt(20))
            b["dlow20"] = (c / l.rolling(20).min() - 1) / sd
            b["dhigh20"] = (c / h.rolling(20).max() - 1) / sd
            b["vrat"] = v / v.rolling(20).mean()
            b["volratio"] = sd / r.rolling(90).std()
            b["wd"] = pd.to_datetime(b.timestamp).dt.weekday
            b["pos"] = np.arange(len(b))
            b["fa"] = (b.regime_trend == "falling") & (b.regime_agitation == "agitated")
            for hz in (3, 5, 10):
                b[f"f{hz}"] = c.shift(-hz) / c - 1
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    feats = ["lw", "uw", "rng", "clv", "r1", "r5", "r20", "dlow20", "dhigh20", "vrat", "volratio"]
    summ = []
    tert = {}
    for hz in (3, 5, 10):
        g = d[d.pos % hz == 0].copy()
        drift = g.groupby("coin")[f"f{hz}"].mean()
        g["ex"] = g[f"f{hz}"] - g.coin.map(drift)
        s = g[g.fa & g.ex.notna()]
        for f in feats:
            x = s[[f, "ex", "timestamp"]].dropna()
            if len(x) < 30: continue
            xc = (x[f] - x[f].mean()) / x[f].std()
            beta = (xc * x.ex).sum() / (xc ** 2).sum()
            e = x.ex - x.ex.mean() - beta * xc
            sc = (xc * e).groupby(x.timestamp).sum()
            G = len(sc)
            se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (xc ** 2).sum()
            q = pd.qcut(x[f].rank(method="first"), 3, labels=["lo", "mid", "hi"])
            m = x.groupby(q).ex.mean()
            summ.append({"h": hz, "feat": f, "n": len(x), "days": G, "beta_per_sd%": beta * 100,
                         "t": beta / se, "lo%": m["lo"] * 100, "mid%": m["mid"] * 100, "hi%": m["hi"] * 100})
        if hz == 5:
            wd = s.groupby("wd").ex.agg(["mean", "count"]); wd["mean"] *= 100
            out["weekday_h5_excess%"] = wd
            out["by_coin_h5_excess%"] = s.groupby("coin").ex.agg(["mean", "count"]).assign(mean=lambda z: z["mean"] * 100)
            out["mean_excess_all_fa_h5%"] = float(s.ex.mean() * 100)
    out["feature_slopes"] = pd.DataFrame(summ).round(3)
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(x.assign(coin=coin, win=w))
    dd = pd.concat(dd)
    dd = dd[dd.book_return.notna()]
    act = dd[dd.book_return != 0]
    out["book_active_days_by_coin"] = act.groupby("coin").book_return.agg(["count", "mean", "std"])
    return out
