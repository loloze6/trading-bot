import numpy as np, pandas as pd

def cl_t(x, f, ycol="ex"):
    x = x[[f, ycol, "timestamp"]].dropna()
    if len(x) < 25 or x[f].std() == 0:
        return None
    xc = (x[f] - x[f].mean()) / x[f].std()
    beta = (xc * x[ycol]).sum() / (xc ** 2).sum()
    e = x[ycol] - x[ycol].mean() - beta * xc
    sc = (xc * e).groupby(x.timestamp).sum()
    G = len(sc)
    se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (xc ** 2).sum()
    return len(x), G, beta * 100, beta / se

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            o, h, l, c = b.open, b.high, b.low, b.close
            r = c.pct_change()
            sd = r.rolling(20).std()
            b["lw"] = (np.minimum(o, c) - l) / c / sd
            b["rng"] = (h - l) / c / sd
            b["clv"] = (c - l) / (h - l).replace(0, np.nan)
            b["lw_x_clv"] = b.lw * b.clv
            b["r1"] = r / sd
            b["r3"] = (c / c.shift(3) - 1) / (sd * np.sqrt(3))
            b["r5"] = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
            b["dhigh20"] = (c / h.rolling(20).max() - 1) / sd
            b["dlow20"] = (c / l.rolling(20).min() - 1) / sd
            b["vrat"] = b.volume / b.volume.rolling(20).mean()
            b["pos"] = np.arange(len(b))
            b["fa"] = (b.regime_trend == "falling") & (b.regime_agitation == "agitated")
            for hz in (1, 2, 3, 5, 10):
                b[f"f{hz}"] = c.shift(-hz) / c - 1
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    feats = ["lw", "lw_x_clv", "rng", "clv", "r1", "r3", "r5", "dhigh20", "dlow20", "vrat"]
    summ = []
    for hz in (1, 2, 3, 5, 10):
        g = d[d.pos % hz == 0].copy()
        drift = g.groupby("coin")[f"f{hz}"].mean()
        g["ex"] = g[f"f{hz}"] - g.coin.map(drift)
        s = g[g.fa & g.ex.notna()]
        for f in feats:
            res = cl_t(s, f)
            if res:
                summ.append({"h": hz, "feat": f, "n": res[0], "days": res[1], "beta%": res[2], "t": res[3]})
        if hz in (1, 2):
            s2 = s.copy()
            q = pd.qcut(s2.dhigh20.rank(method="first"), 4, labels=False)
            out[f"dhigh20_quartile_h{hz}_ex%"] = s2.groupby(q).ex.agg(["mean", "count"]).assign(mean=lambda z: z["mean"] * 100)
            q2 = pd.qcut(s2.r5.rank(method="first"), 4, labels=False)
            out[f"r5_quartile_h{hz}_ex%"] = s2.groupby(q2).ex.agg(["mean", "count"]).assign(mean=lambda z: z["mean"] * 100)
            out[f"by_coin_h{hz}"] = s2.groupby("coin").ex.agg(["mean", "count"]).assign(mean=lambda z: z["mean"] * 100)
    out["slopes"] = pd.DataFrame(summ).round(3)
    # lower-shadow among days closing in upper half (the brief's situation), h=2 and h=5
    for hz in (2, 5):
        g = d[d.pos % hz == 0].copy()
        drift = g.groupby("coin")[f"f{hz}"].mean()
        g["ex"] = g[f"f{hz}"] - g.coin.map(drift)
        s = g[g.fa & g.ex.notna() & (g.clv > 0.5)]
        res = cl_t(s, "lw")
        out[f"lw_in_upper_close_h{hz}"] = str(res)
    # book: top/bottom days
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(x.assign(coin=coin, win=w))
    dd = pd.concat(dd)
    act = dd[dd.book_return.notna() & (dd.book_return != 0)]
    bk = act.groupby("day").book_return.mean()
    out["book_daily_mean_bps"] = float(bk.mean() * 1e4)
    out["book_days"] = int(len(bk))
    top = bk.sort_values()
    out["share_gain_top10_days"] = float(top.tail(10).sum() / bk.sum())
    out["share_loss_bottom10_days"] = float(top.head(10).sum() / bk.sum())
    return out
