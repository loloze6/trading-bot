def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    def tday(df, col):
        g = df.groupby("day")[col].sum()
        n = len(g)
        if n < 3: return np.nan
        return g.mean() / (g.std(ddof=1) / np.sqrt(n)) if g.std(ddof=1) > 0 else np.nan
    rows = []
    for H in [1, 3, 5, 10]:
        for coin, wins in bars.items():
            # drift: mean H-bar grid return over all windows
            rets = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - H, H)
                rets += list(c[idx + H] / c[idx] - 1)
            drift = np.mean(rets) if rets else np.nan
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].values
                oc = b[[x for x in b.columns if x.startswith("other_close_")]].astype(float)
                lr = np.log(oc).diff(3)
                mk3 = lr.mean(axis=1).values
                own3 = np.log(pd.Series(c)).diff(3).values
                fwd_mk = (oc.shift(-H) / oc - 1).mean(axis=1).values
                idx = np.arange(0, len(c) - H, H)
                for i in idx:
                    f = b["forecast"].iloc[i]
                    if not (f < 0): continue
                    r = c[i + H] / c[i] - 1
                    rows.append(dict(H=H, coin=coin, w=w, year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     day=str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                     f=abs(f), unus=-(r - drift), tot=-r, mkfwd=-fwd_mk[i],
                                     rel=-(r - fwd_mk[i]), gap=own3[i] - mk3[i], mk3=mk3[i]))
    d = pd.DataFrame(rows)
    def summ(g):
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), unus=g["unus"].mean()*100,
                              t=tday(g, "unus"), tot=g["tot"].mean()*100, mkt_fall=g["mkfwd"].mean()*100,
                              rel=g["rel"].mean()*100, t_rel=tday(g, "rel")))
    out["by_horizon"] = d.groupby("H").apply(summ)
    d5 = d[d.H == 5].copy()
    out["h5_by_trend"] = d5.groupby("trend").apply(summ)
    out["h5_by_agit"] = d5.groupby("agit").apply(summ)
    out["h5_by_year"] = d5.groupby("year").apply(summ)
    out["h5_by_coin"] = d5.groupby("coin").apply(summ)
    d5["fq"] = pd.qcut(d5["f"].rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    out["h5_by_forecast_q"] = d5.groupby("fq").apply(summ)
    d5["gq"] = pd.qcut(d5["gap"].rank(method="first"), 4, labels=["g1", "g2", "g3", "g4"])
    out["h5_by_gap_q"] = d5.groupby("gq").apply(summ)
    d5["mq"] = pd.qcut(d5["mk3"].rank(method="first"), 4, labels=["deepfall", "m2", "m3", "smallfall"])
    out["h5_by_mktfall_q"] = d5.groupby("mq").apply(summ)
    d10 = d[d.H == 10].copy()
    out["h10_by_trend"] = d10.groupby("trend").apply(summ)
    return out
