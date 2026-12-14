def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    usual = {}
    for coin, ws in data["bars"].items():
        allr = {h: [] for h in (1,2,3,5,10)}
        for w, b in ws.items():
            c = b["close"].values
            for h in allr:
                idx = np.arange(0, len(c)-h, h)
                allr[h].extend(list(c[idx+h]/c[idx]-1))
        drift[coin] = {h: np.mean(v) if len(v) else np.nan for h, v in allr.items()}
        usual[coin] = {h: np.std(v, ddof=1) if len(v)>1 else np.nan for h, v in allr.items()}
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd = r.rolling(20).std()
            z = r/sd
            vr = b["volume"]/b["volume"].shift(1).rolling(20).mean()
            reg = (b["regime_trend"]=="choppy") & (b["regime_agitation"]=="agitated")
            n = len(b)
            for i in range(n):
                rows.append(dict(coin=coin, w=w, i=i, z=z.iloc[i], vr=vr.iloc[i], reg=bool(reg.iloc[i]),
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                 day=str(b["timestamp"].iloc[i])[:10], year=str(b["timestamp"].iloc[i])[:4],
                                 fc=b["forecast"].iloc[i],
                                 **{f"f{h}": (c.iloc[i+h]/c.iloc[i]-1) if i+h<n else np.nan for h in (1,2,3,5,10)}))
    df = pd.DataFrame(rows)
    out = {}
    def summ(sub, h):
        sub = sub.dropna(subset=[f"f{h}"])
        if len(sub)==0: return pd.Series(dict(n=0))
        u = -(sub[f"f{h}"] - sub["coin"].map(lambda k: drift[k][h]))
        tot = -sub[f"f{h}"]
        g = u.groupby(sub["day"]).sum()
        t = g.mean()/(g.std(ddof=1)/np.sqrt(len(g))) * 1.0 if len(g)>1 else np.nan
        return pd.Series(dict(n=len(sub), days=len(g), unusual=u.mean(), total=tot.mean(), t_day=t,
                              median=u.median(), share_pos=(u>0).mean()))
    # horizons on grid of h
    res = {}
    for h in (1,2,3,5,10):
        s = df[(df.i % h==0) & df.reg & (df.z>=2)]
        res[f"h{h}"] = summ(s, h)
    out["by horizon, z>=2 in regime"] = pd.DataFrame(res).T
    g5 = df[(df.i%5==0)]
    s5 = g5[g5.reg & (g5.z>=2)].copy()
    out["by coin h5"] = pd.DataFrame({k: summ(v,5) for k,v in s5.groupby("coin")}).T
    out["by year h5"] = pd.DataFrame({k: summ(v,5) for k,v in s5.groupby("year")}).T
    s5["vq"] = pd.qcut(s5["vr"], 3, labels=["light","mid","heavy"])
    out["by volume tercile h5"] = pd.DataFrame({k: summ(v,5) for k,v in s5.groupby("vq")}).T
    s5["zq"] = pd.cut(s5["z"], [2,2.5,3,100])
    out["by z band h5"] = pd.DataFrame({str(k): summ(v,5) for k,v in s5.groupby("zq")}).T
    # wider situation: z>=1.5, and other regimes for context
    for lab, m in [("z>=1.5 regime", g5.reg & (g5.z>=1.5)), ("z>=2 all regimes", g5.z>=2),
                   ("z>=2 choppy any", (g5.trend=="choppy")&(g5.z>=2)), ("z>=2 agitated any", (g5.agit=="agitated")&(g5.z>=2))]:
        out.setdefault("context h5", {})[lab] = summ(g5[m],5)
    out["context h5"] = pd.DataFrame(out["context h5"]).T
    out["corr vr vs unusual h5"] = float(np.corrcoef(s5.dropna(subset=["f5","vr"])["vr"], -s5.dropna(subset=["f5","vr"])["f5"])[0,1])
    out["regime coin-days per coin"] = df[df.reg].groupby("coin").size()
    return out
