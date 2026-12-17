def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 10
    rows = []
    drift = {}
    usual = {}
    # first pass: per coin drift
    for coin, ws in data["bars"].items():
        rets = []
        for w, b in ws.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                rets.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(rets) if rets else np.nan
        usual[coin] = np.std(rets) if rets else np.nan
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            past10 = c / c.shift(10) - 1
            vol20 = r1.rolling(20).std()
            volrank = vol20.rolling(90, min_periods=40).rank(pct=True)
            hi20 = b["high"].rolling(20).max(); lo20 = b["low"].rolling(20).min()
            pos20 = (c - lo20) / (hi20 - lo20)
            rng = (b["high"] - b["low"]) / c
            clv = (c - b["low"]) / (b["high"] - b["low"])
            tc = b.get("debug_info.components.touches.last_history_value")
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, len(b) - H, H):
                fr = c.iloc[i + H] / c.iloc[i] - 1
                rows.append(dict(coin=coin, w=w, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                 wd=ts.iloc[i].dayofweek, fwd=fr, ex=fr - drift[coin],
                                 z=(fr - drift[coin]) / usual[coin],
                                 r1=r1.iloc[i], past10=past10.iloc[i], volrank=volrank.iloc[i],
                                 pos20=pos20.iloc[i], rng=rng.iloc[i], clv=clv.iloc[i],
                                 active=(b["regime"].iloc[i] == "trending"),
                                 touch=(tc.iloc[i] if tc is not None else np.nan),
                                 fc=b["forecast"].iloc[i],
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    d = pd.DataFrame(rows)
    out = {}
    def summ(g):
        return pd.Series(dict(n=len(g), mean_ex=g["ex"].mean(), mean_z=g["z"].mean(),
                              t=stats.ttest_1samp(g["ex"], 0).statistic if len(g) > 2 else np.nan,
                              up_share=(g["fwd"] > 0).mean()))
    out["all grid"] = summ(d)
    out["by active slot"] = d.groupby("active").apply(summ)
    out["by touch count (active)"] = d[d.active].assign(tb=lambda x: x.touch.clip(upper=7)).groupby("tb").apply(summ)
    out["by regime"] = d.groupby(["trend", "agit"]).apply(summ)
    out["active by regime"] = d[d.active].groupby(["trend", "agit"]).apply(summ)
    for col in ["r1", "past10", "volrank", "pos20", "rng", "clv"]:
        dd = d.dropna(subset=[col])
        dd = dd.assign(q=pd.qcut(dd[col], 5, labels=False, duplicates="drop"))
        out["quintile " + col] = dd.groupby("q").apply(summ)
    out["by weekday"] = d.groupby("wd").apply(summ)
    out["by year"] = d.groupby("year").apply(summ)
    # book daily returns by regime and position
    dl = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            nr = b["close"].shift(-1) / b["close"] - 1
            pos = b["postRebalance_current_allocation"]
            dl.append(pd.DataFrame(dict(g=pos * nr, nr=nr, pos=pos, trend=b["regime_trend"], agit=b["regime_agitation"])))
    dl = pd.concat(dl).dropna()
    inpos = dl[dl.pos != 0]
    out["position gain by regime (bps)"] = inpos.groupby(["trend", "agit"]).agg(n=("g", "size"), gain_bps=("g", lambda x: x.mean() * 1e4), coin_bps=("nr", lambda x: x.mean() * 1e4))
    return out
