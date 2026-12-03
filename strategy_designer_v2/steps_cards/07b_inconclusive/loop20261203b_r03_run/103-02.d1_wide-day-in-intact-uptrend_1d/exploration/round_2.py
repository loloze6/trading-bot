def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    drift = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in (1,3,5,10)}
        for w, b in wins.items():
            c = b["close"].values
            for h in allr:
                idx = np.arange(0, len(c)-h, h)
                allr[h] += list(c[idx+h]/c[idx]-1)
        drift[coin] = {h: np.mean(v) for h, v in allr.items()}
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            sd = r.rolling(20).std()
            width = (b["high"]-b["low"])/c/sd
            loc = (c-b["low"])/(b["high"]-b["low"])
            up20 = c/c.shift(20)-1
            ra = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="agitated")
            n = len(b)
            for i in range(1, n-5, 5):
                if not ra.iloc[i] or np.isnan(width.iloc[i]): continue
                rec = dict(coin=coin, win=w, fc=b["forecast"].iloc[i], width=width.iloc[i],
                           ret=r.iloc[i], loc=loc.iloc[i], up20=up20.iloc[i],
                           sret=width.iloc[i]*np.sign(r.iloc[i]))
                for h in (1,3,5,10):
                    if i+h < n:
                        rec[f"x{h}"] = c.iloc[i+h]/c.iloc[i]-1-drift[coin][h]
                rows.append(rec)
    df = pd.DataFrame(rows)
    def summ(g, col="x5"):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean()/(x.std(ddof=1)/np.sqrt(len(x))) if len(x)>1 else np.nan})
    out = {}
    df["wter"] = pd.qcut(df.width.rank(method="first"), 3, labels=["low","mid","top"])
    df["upday"] = df.ret > 0
    out["RA grid(offset1) by upday x wter"] = df.groupby(["upday","wter"]).apply(summ)
    out["RA by upday"] = df.groupby("upday").apply(summ)
    df["lter"] = pd.qcut(df["loc"].rank(method="first"), 3, labels=["lowclose","midclose","highclose"])
    out["RA by close location"] = df.groupby("lter").apply(summ)
    up = df[df.upday]
    out["upday width-x5 spearman"] = str(stats.spearmanr(up.width, up.x5, nan_policy="omit"))
    out["signed width-x5 spearman"] = str(stats.spearmanr(df.sret, df.x5, nan_policy="omit"))
    out["signed width-x3 spearman"] = str(stats.spearmanr(df.sret, df.x3, nan_policy="omit"))
    out["upday by horizon"] = pd.DataFrame({h: summ(up, f"x{h}") for h in (1,3,5,10)}).T
    out["downday by horizon"] = pd.DataFrame({h: summ(df[~df.upday], f"x{h}") for h in (1,3,5,10)}).T
    return out
