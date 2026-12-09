def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allgrid = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            for i in range(0, n - 10, 10):
                allgrid.append(c[i+10]/c[i]-1)
        cmean = np.mean(allgrid) if allgrid else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            age = b.get("debug_info.components.fall_age.last_history_value")
            for i in range(0, n - 10, 10):
                if b.loc[i, "regime_trend"] != "falling":
                    continue
                f5 = c[i+5]/c[i]-1 if i+5 < n else np.nan
                f20 = c[i+20]/c[i]-1 if i+20 < n else np.nan
                rows.append(dict(coin=coin, w=w, year=pd.Timestamp(b.loc[i,"timestamp"]).year,
                    fc=b.loc[i,"forecast"], r10=(c[i]/c[i-10]-1) if i>=10 else np.nan,
                    age=age.iloc[i] if age is not None else np.nan,
                    agit=b.loc[i,"regime_agitation"],
                    y10=c[i+10]/c[i]-1-cmean, y5=f5, y20=f20, raw10=c[i+10]/c[i]-1))
    d = pd.DataFrame(rows)
    out = {}
    def slope_t(x, y):
        m = x.notna() & y.notna()
        if m.sum() < 10: return (np.nan, int(m.sum()))
        r = stats.linregress(x[m], y[m])
        return (round(r.slope/r.stderr, 2), int(m.sum()))
    out["n cases"] = len(d)
    out["age describe"] = d["age"].describe()
    res = {}
    res["fc->y10"] = slope_t(d.fc, d.y10)
    res["r10->y10"] = slope_t(d.r10, d.y10)
    res["age->y10 (neg age; higher=younger)"] = slope_t(d.age, d.y10)
    res["fc->y5"] = slope_t(d.fc, d.y5)
    res["fc->y20"] = slope_t(d.fc, d.y20)
    res["age->y20"] = slope_t(d.age, d.y20)
    res["r10->y20"] = slope_t(d.r10, d.y20)
    out["slopes (t, n)"] = pd.DataFrame(res, index=["t","n"]).T
    out["by coin"] = d.groupby("coin").apply(lambda g: pd.Series({"n":len(g),"t_fc":slope_t(g.fc,g.y10)[0],"t_age":slope_t(g.age,g.y10)[0],"t_r10":slope_t(g.r10,g.y10)[0],"mean_y10":g.y10.mean()}))
    out["by agitation"] = d.groupby("agit").apply(lambda g: pd.Series({"n":len(g),"t_fc":slope_t(g.fc,g.y10)[0],"t_age":slope_t(g.age,g.y10)[0],"t_r10":slope_t(g.r10,g.y10)[0],"mean_y10":g.y10.mean()}))
    out["by year"] = d.groupby("year").apply(lambda g: pd.Series({"n":len(g),"t_fc":slope_t(g.fc,g.y10)[0],"mean_y10":g.y10.mean()}))
    d["ageb"] = pd.cut(-d["age"], [0,40,80,150,250,10000])
    out["by age bucket (days below SMA)"] = d.groupby("ageb").agg(n=("y10","size"), mean_y10=("y10","mean"), mean_y20=("y20","mean"), sd=("y10","std"))
    d["r10q"] = pd.qcut(d["r10"], 5, labels=False)
    out["by r10 quintile"] = d.groupby("r10q").agg(n=("y10","size"), r10=("r10","mean"), mean_y10=("y10","mean"))
    d["fcq"] = pd.qcut(d["fc"], 5, labels=False, duplicates="drop")
    out["by fc quintile"] = d.groupby("fcq").agg(n=("y10","size"), fc=("fc","mean"), mean_y10=("y10","mean"))
    return out
