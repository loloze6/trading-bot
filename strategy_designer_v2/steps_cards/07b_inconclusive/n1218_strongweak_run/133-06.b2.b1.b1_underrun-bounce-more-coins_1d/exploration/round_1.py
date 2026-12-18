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
            r = c[1:]/c[:-1]-1
            allr.append(r)
        allr = np.concatenate(allr)
        drift[coin] = np.nanmean(allr)
        usual[coin] = np.nanstd(allr)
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
            n = len(df)
            for h in [1, 2, 3, 5]:
                fwd = c.shift(-h)/c - 1
                df[f"f{h}"] = fwd
            ts = pd.to_datetime(df["timestamp"])
            for i in range(n):
                if not (fc.iloc[i] > 0):
                    continue
                rows.append(dict(coin=coin, win=w, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                 fc=fc.iloc[i], mkt=mkt.iloc[i], gap=lr.iloc[i]-mkt.iloc[i],
                                 own=lr.iloc[i], breadth=nbreadth.iloc[i],
                                 trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i],
                                 **{f"x{h}": df[f"f{h}"].iloc[i] - h*drift[coin] for h in [1,2,3,5]},
                                 z1=(df["f1"].iloc[i]-drift[coin])/usual[coin]))
    d = pd.DataFrame(rows)
    def tclus(s, days):
        g = pd.DataFrame({"v": s, "d": days}).dropna().groupby("d")["v"].sum()
        n_cases = s.notna().sum()
        if len(g) < 3: return np.nan, len(g)
        m = g.mean(); se = g.std(ddof=1)/np.sqrt(len(g))
        return m/se, len(g)
    def summ(sub, col="x1"):
        t, nd = tclus(sub[col], sub["day"])
        return pd.Series({"n": sub[col].notna().sum(), "days": nd, "mean%": sub[col].mean()*100, "t_day": t})
    out = {}
    out["all_by_h"] = pd.DataFrame({h: summ(d, f"x{h}") for h in ["x1","x2","x3","x5"]}).T
    out["by_coin"] = d.groupby("coin").apply(summ)
    out["by_window"] = d.groupby("win").apply(summ)
    out["by_trend"] = d.groupby("trend").apply(summ)
    out["by_agit"] = d.groupby("agit").apply(summ)
    out["by_trend_agit"] = d.groupby(["trend","agit"]).apply(summ)
    d["fcq"] = pd.qcut(d["fc"], 5, labels=False, duplicates="drop")
    d["mktq"] = pd.qcut(d["mkt"], 5, labels=False)
    d["gapq"] = pd.qcut(d["gap"], 5, labels=False)
    d["breq"] = pd.qcut(d["breadth"].rank(method="first"), 4, labels=False)
    out["by_fc_q"] = d.groupby("fcq").apply(summ)
    out["by_mkt_q(0=deepest fall)"] = d.groupby("mktq").apply(summ)
    out["by_gap_q(0=furthest behind)"] = d.groupby("gapq").apply(summ)
    out["by_mkt_q_h3"] = d.groupby("mktq").apply(lambda s: summ(s, "x3"))
    out["by_gap_q_h3"] = d.groupby("gapq").apply(lambda s: summ(s, "x3"))
    out["spearman"] = pd.Series({k: stats.spearmanr(d[v], d["x1"], nan_policy="omit")[0] for k, v in
                                 [("fc","fc"),("mkt","mkt"),("gap","gap"),("own","own")]})
    return out
