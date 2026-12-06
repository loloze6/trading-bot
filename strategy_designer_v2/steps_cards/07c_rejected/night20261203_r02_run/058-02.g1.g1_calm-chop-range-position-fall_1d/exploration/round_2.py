def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            hi = b["high"].rolling(20).max(); lo = b["low"].rolling(20).min()
            pos = 2*(b["close"]-lo)/(hi-lo) - 1
            ret20 = b["close"]/b["close"].shift(20) - 1
            cc = (b["regime_trend"]=="choppy") & (b["regime_agitation"]=="calm")
            n = len(b)
            for h in (5,10):
                fr = b["close"].shift(-h)/b["close"] - 1
                for i in range(0, n, h):
                    if i+h < n:
                        rows.append(dict(coin=coin, w=w, h=h, pos=pos.iloc[i], ret20=ret20.iloc[i],
                                         fc=b["forecast"].iloc[i], cc=bool(cc.iloc[i]),
                                         r=fr.iloc[i], ts=b["timestamp"].iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["r"])
    drift = df.groupby(["coin","h"])["r"].mean().rename("drift")
    df = df.join(drift, on=["coin","h"]); df["ex"] = df["r"]-df["drift"]
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    def summ(g):
        return pd.Series({"n": len(g), "mean_ex%": 100*g["ex"].mean(),
                          "t": g["ex"].mean()/(g["ex"].std()/np.sqrt(len(g))) if len(g)>2 else np.nan})
    c = df[df.cc].dropna(subset=["pos"]).copy()
    c["fc_neg"] = c["fc"] < 0
    c["pos_low"] = c["pos"] < 0
    out["cc: forecast<0 vs raw pos<0 (h)"] = c.groupby(["h","fc_neg","pos_low"]).apply(summ)
    # weighted short gain with recorded forecast, as verdict does, explore half
    for h in (5,10):
        s = c[(c.h==h)&(c.fc<0)]
        if len(s)>2:
            wgt = s["fc"].abs(); g = -s["ex"]
            m = (g*wgt).sum()/wgt.sum()
            dev = ((g-m)*wgt).groupby(s["day"]).sum()
            se = np.sqrt((dev**2).sum())/wgt.sum()
            out[f"verdict-like weighted short gain h{h}"] = pd.Series({"mean%":100*m,"t":m/se,"n":len(s)})
        # raw-depth weighted: weight = -pos for pos<0
        s2 = c[(c.h==h)&(c.pos<0)]
        wgt = -s2["pos"]; g = -s2["ex"]
        m = (g*wgt).sum()/wgt.sum()
        dev = ((g-m)*wgt).groupby(s2["day"]).sum()
        se = np.sqrt((dev**2).sum())/wgt.sum()
        out[f"raw-depth weighted short gain h{h}"] = pd.Series({"mean%":100*m,"t":m/se,"n":len(s2),"days":s2["day"].nunique()})
        out[f"spearman pos vs ex h{h}, pos<0"] = pd.Series({"rho": stats.spearmanr(s2["pos"], s2["ex"])[0], "n": len(s2)})
    c5 = c[c.h==5]
    out["cc h5 corr fc vs raw pos"] = pd.Series({"spearman": stats.spearmanr(c5["fc"], c5["pos"])[0]})
    c5 = c5.dropna(subset=["ret20"]).copy()
    c5["r20q"] = pd.qcut(c5["ret20"], 3, labels=["fell","flat","rose"])
    out["cc h5 by 20d return tercile"] = c5.groupby("r20q").apply(summ)
    out["cc h5 low pos by 20d return tercile"] = c5[c5.pos<0].groupby("r20q").apply(summ)
    return out
