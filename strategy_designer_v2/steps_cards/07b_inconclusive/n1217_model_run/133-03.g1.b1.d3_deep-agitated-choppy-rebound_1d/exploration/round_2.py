def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            allret.append(pd.Series(b["close"].astype(float).values).pct_change().dropna())
        mu = pd.concat(allret).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(60, min_periods=20).std()
            sf = (-r / sd).clip(lower=0)
            f1 = c.shift(-1) / c - 1
            for i in range(len(b)):
                rows.append(dict(coin=coin, win=w, pos=i, ret=r[i], sf=sf[i], sd=sd[i],
                                 trend=b["regime_trend"][i], agit=b["regime_agitation"][i],
                                 fc=b["forecast"][i], alloc=b["postRebalance_current_allocation"][i],
                                 x1=f1[i] - mu, f1=f1[i]))
    d = pd.DataFrame(rows).dropna(subset=["x1", "sf"])
    d["reg"] = d["trend"] + " " + d["agit"]
    down = d[d["ret"] < 0].copy()
    edges = [0, 0.2224, 0.5208, 0.8522, 100]
    down["q"] = pd.cut(down["sf"], edges, labels=False)
    def summ(g):
        x = g["x1"]; n = len(x)
        if n < 3: return pd.Series(dict(n=n))
        px = g["x1"] * g["alloc"]
        return pd.Series(dict(n=n, mean_pct=100*x.mean(), t=x.mean()/(x.std()/np.sqrt(n)),
                              mean_alloc=g["alloc"].mean(), mean_fc=g["fc"].mean(),
                              pos_x_pct=100*px.mean(), t_pos=px.mean()/(px.std()/np.sqrt(n)),
                              sd_pct=100*g["sd"].mean()))
    out = {}
    ca = down[down["reg"] == "choppy agitated"]
    out["CA_by_q_with_alloc"] = ca.groupby("q").apply(summ)
    out["CA_top_q_by_coin"] = ca[ca["q"] == 3].groupby("coin").apply(summ)
    out["CA_q23_by_year_proxy_win"] = ca[ca["q"] >= 2].assign(wg=ca["win"].str[1:].astype(int)//4).groupby("wg").apply(summ)
    for reg in ["falling agitated", "choppy calm", "rising agitated", "falling calm"]:
        out[f"{reg}_by_q"] = down[down["reg"] == reg].groupby("q").apply(summ)
    agit = down[down["agit"] == "agitated"]
    out["agitated_top_q_by_coin"] = agit[agit["q"] == 3].groupby("coin").apply(summ)
    # graded: correlation of sf with x1 by group
    def corr(g):
        return pd.Series(dict(n=len(g), corr_sf=g["sf"].corr(g["x1"]), corr_sf2=(g["sf"]**2).corr(g["x1"])))
    out["corr_by_agit"] = down.groupby("agit").apply(corr)
    out["corr_by_reg"] = down.groupby("reg").apply(corr)
    return out
