def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            c = df["close"].astype(float).values
            allr.append(c[1:]/c[:-1]-1)
        allr = np.concatenate(allr)
        drift[coin] = np.nanmean(allr)
        usual[coin] = np.nanstd(allr, ddof=1)
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            lr = np.log(c).diff()
            oc = [col for col in df.columns if col.startswith("other_close_")]
            olr = np.log(df[oc].astype(float)).diff()
            mkt = olr.mean(axis=1)
            nbreadth = (olr < 0).sum(axis=1) / olr.notna().sum(axis=1)
            fc = df["forecast"].astype(float)
            ts = pd.to_datetime(df["timestamp"])
            fw = {h: (c.shift(-h)/c - 1) for h in [1, 2, 3, 5]}
            for i in range(len(df)):
                if not (fc.iloc[i] > 0):
                    continue
                r = dict(coin=coin, win=w, pos=i, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                         fc=fc.iloc[i], mkt=mkt.iloc[i], gap=lr.iloc[i]-mkt.iloc[i],
                         own=lr.iloc[i], breadth=nbreadth.iloc[i],
                         trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i])
                for h in [1, 2, 3, 5]:
                    r[f"x{h}"] = fw[h].iloc[i] - h*drift[coin]
                    r[f"tot{h}"] = fw[h].iloc[i]
                r["z1"] = (fw[1].iloc[i]-drift[coin])/usual[coin]
                rows.append(r)
    d = pd.DataFrame(rows)
    def tclus(s, days):
        g = pd.DataFrame({"v": s.values, "d": days.values}).dropna().groupby("d")["v"].sum()
        if len(g) < 3: return np.nan, len(g)
        return g.mean()/(g.std(ddof=1)/np.sqrt(len(g))), len(g)
    def summ(sub, col="x1"):
        if col != "x1":
            h = int(col[-1])
            sub = sub[sub["pos"] % h == 0]
        t, nd = tclus(sub[col], sub["day"])
        tc = "tot" + col[-1]
        return pd.Series({"n": sub[col].notna().sum(), "days": nd, "unusual%": sub[col].mean()*100,
                          "total%": sub[tc].mean()*100, "t_day": t})
    out = {}
    out["all_by_h"] = pd.DataFrame({h: summ(d, h) for h in ["x1", "x2", "x3", "x5"]}).T
    out["by_coin"] = d.groupby("coin").apply(summ)
    out["by_window"] = d.groupby("win").apply(summ)
    out["by_year"] = d.groupby("year").apply(summ)
    out["by_trend"] = d.groupby("trend").apply(summ)
    out["by_agit"] = d.groupby("agit").apply(summ)
    out["by_trend_agit"] = d.groupby(["trend", "agit"]).apply(summ)
    d["fcq"] = pd.qcut(d["fc"].rank(method="first"), 5, labels=False)
    d["mktq"] = pd.qcut(d["mkt"], 5, labels=False)
    d["gapq"] = pd.qcut(d["gap"], 5, labels=False)
    d["breq"] = pd.qcut(d["breadth"].rank(method="first"), 4, labels=False)
    out["by_fc_q(4=largest)"] = d.groupby("fcq").apply(summ)
    out["by_mkt_q(0=deepest fall)"] = d.groupby("mktq").apply(summ)
    out["by_gap_q(0=furthest behind)"] = d.groupby("gapq").apply(summ)
    out["by_breadth_q(3=most fell)"] = d.groupby("breq").apply(summ)
    out["by_mkt_q_h3"] = d.groupby("mktq").apply(lambda s: summ(s, "x3"))
    out["by_mkt_q_agit"] = d.groupby(["agit", "mktq"]).apply(summ)
    out["spearman_x1"] = pd.Series({k: stats.spearmanr(d[k], d["x1"], nan_policy="omit")[0]
                                    for k in ["fc", "mkt", "gap", "own"]})
    out["strength_mean_z1"] = float(d["z1"].mean())
    return out
