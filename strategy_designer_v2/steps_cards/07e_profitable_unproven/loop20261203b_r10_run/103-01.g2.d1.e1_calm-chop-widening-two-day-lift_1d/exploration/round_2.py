def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    res = {}
    for h in [1, 2, 3, 5]:
        cells = []
        for c, ws in data["bars"].items():
            allr = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(b) - h, h)
                allr += list(cl[idx + h] / cl[idx] - 1)
            mu = np.mean(allr)
            sd = np.std(allr, ddof=1)
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                cl = b["close"]
                rng = (b["high"] - b["low"]) / cl
                avg20 = rng.rolling(20).mean()
                dret = cl.pct_change()
                ret3 = cl / cl.shift(3) - 1
                ret10 = cl / cl.shift(10) - 1
                clv = (cl - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
                ratio3 = rng.rolling(3).mean() / avg20 - 1
                hi20 = b["high"].rolling(20).max(); lo20 = b["low"].rolling(20).min()
                pos20 = (cl - lo20) / (hi20 - lo20).replace(0, np.nan)
                ts = pd.to_datetime(b["timestamp"])
                for i in range(0, len(b) - h, h):
                    if b.regime_trend[i] == "choppy" and b.regime_agitation[i] == "calm":
                        cells.append(dict(coin=c, win=w, day=ts[i].floor("D"),
                                          ex=cl[i + h] / cl[i] - 1 - mu, sd=sd,
                                          dsc=dret[i] / avg20[i], r3sc=ret3[i] / avg20[i],
                                          r10sc=ret10[i] / avg20[i], clv=clv[i], ratio=ratio3[i],
                                          pos20=pos20[i], f=b.forecast[i]))
        X = pd.DataFrame(cells).dropna()
        row = {"n": len(X), "days": X.day.nunique()}
        for v in ["dsc", "r3sc", "r10sc", "clv", "ratio", "pos20"]:
            s = stats.linregress(X[v], X.ex)
            row["t_" + v] = s.slope / s.stderr
        # down-day graded: depth of down day, scaled
        dn = X[X.dsc < 0].copy()
        dn["sig"] = -dn.dsc
        s = stats.linregress(dn.sig, dn.ex)
        row["n_down"] = len(dn); row["t_downdepth"] = s.slope / s.stderr
        row["ex_down_pct"] = dn.ex.mean() * 100
        # day-clustered t for down-day unusual move
        dd = dn.groupby("day").ex.sum()
        row["t_down_dayclust"] = dd.sum() / np.sqrt((dd ** 2).sum() - (dd.sum() ** 2) / len(dd)) if len(dd) > 1 else np.nan
        row["ex_up_pct"] = X[X.dsc > 0].ex.mean() * 100
        res[h] = row
        if h == 2:
            X["q"] = pd.qcut(X.dsc, 5, labels=False)
            out["h2_dsc_q"] = X.groupby("q").agg(n=("ex", "size"), ex_pct=("ex", lambda v: v.mean() * 100), dsc=("dsc", "mean"))
            X["qc"] = pd.qcut(X.clv, 4, labels=False)
            out["h2_clv_q"] = X.groupby("qc").agg(n=("ex", "size"), ex_pct=("ex", lambda v: v.mean() * 100))
            X["q3"] = pd.qcut(X.r3sc, 5, labels=False)
            out["h2_r3_q"] = X.groupby("q3").agg(n=("ex", "size"), ex_pct=("ex", lambda v: v.mean() * 100), r3=("r3sc", "mean"))
            out["h2_down_by_coin"] = dn.groupby("coin").agg(n=("ex", "size"), ex_pct=("ex", lambda v: v.mean() * 100))
            out["h2_down_by_win"] = dn.groupby("win").agg(n=("ex", "size"), ex_pct=("ex", lambda v: v.mean() * 100))
            # wide x down interaction
            X["wide"] = X.ratio > 0
            X["down"] = X.dsc < 0
            out["h2_wide_down"] = X.groupby(["wide", "down"]).agg(n=("ex", "size"), ex_pct=("ex", lambda v: v.mean() * 100))
    out["by_h"] = pd.DataFrame(res).T
    # trades: how concentrated, by coin
    T = []
    for c, ws in data["trades"].items():
        for w, t in ws.items():
            t = t.copy(); t["coin"] = c; t["win"] = w; T.append(t)
    T = pd.concat(T)
    out["trades_by_coin"] = T.groupby("coin").agg(n=("net_profit_loss_percent", "size"), sum=("net_profit_loss_percent", "sum"),
                                                   mean=("net_profit_loss_percent", "mean"), win=("net_profit_loss_percent", lambda v: (v > 0).mean()))
    return out
