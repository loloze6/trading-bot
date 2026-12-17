def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float).values
            m = b["market_return"].astype(float).values
            n = len(b)
            lr = np.full(n, np.nan); lr[1:] = np.log(c[1:]/c[:-1])
            mlog = np.log1p(m)
            gap = pd.Series(lr - mlog)
            z = (gap - gap.rolling(60, min_periods=20).mean()) / gap.rolling(60, min_periods=20).std()
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            for h in (1, 2, 3, 5, 10):
                for i in range(0, n - h, h):
                    fwd = c[i+h]/c[i]-1
                    fm = np.expm1(np.nansum(mlog[i+1:i+h+1]))
                    rows.append(dict(coin=coin, w=w, h=h, gap=gap[i], z=z[i], mkt=mlog[i], fwd=fwd,
                                     rel=fwd-fm, tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     yr=pd.Timestamp(day[i]).year, day=day[i]))
    df = pd.DataFrame(rows).dropna(subset=["gap", "fwd"])
    def cl(d, x, y):
        X = d[x].values - d[x].mean(); Y = d[y].values
        b = (X*Y).sum()/(X*X).sum(); a = Y.mean() - b*d[x].mean()
        e = Y - a - b*d[x].values
        s = pd.Series(X*e).groupby(d["day"].values).sum()
        se = np.sqrt((s**2).sum())/(X*X).sum()
        return b, b/se
    def tmean(d, y):
        g = d[y].groupby(d["day"]).sum()
        mu = d[y].mean(); 
        dev = (d[y]-mu).groupby(d["day"]).sum()
        return mu, mu*len(d)/np.sqrt((dev**2).sum())
    out = {}
    res = {}
    for h in (1, 2, 3, 5, 10):
        d = df[df.h == h].copy()
        d["ex"] = d["fwd"] - d.groupby("coin")["fwd"].transform("mean")
        r = {}
        r["n"] = len(d); r["days"] = d["day"].nunique()
        r["b ex~gap"], r["t ex~gap cl"] = cl(d, "gap", "ex")
        r["b rel~gap"], r["t rel~gap cl"] = cl(d, "gap", "rel")
        dz = d.dropna(subset=["z"])
        r["b ex~z"], r["t ex~z cl"] = cl(dz, "z", "ex")
        r["b ex~mkt"], r["t ex~mkt cl"] = cl(d, "mkt", "ex")
        lead = d[d.gap > 0]; lag = d[d.gap < 0]
        r["b ex~gap lead side"], r["t lead cl"] = cl(lead, "gap", "ex")
        r["b ex~gap lag side"], r["t lag cl"] = cl(lag, "gap", "ex")
        q = d["gap"].quantile(0.9)
        top = d[d.gap >= q]
        r["top10% ex %"], r["top10% t"] = tmean(top, "ex"); r["top10% ex %"] *= 100
        bot = d[d.gap <= d["gap"].quantile(0.1)]
        r["bot10% ex %"], r["bot10% t"] = tmean(bot, "ex"); r["bot10% ex %"] *= 100
        res[f"h{h}"] = r
    out["by horizon (day-clustered)"] = pd.DataFrame(res)
    d = df[df.h == 3].copy()
    d["ex"] = d["fwd"] - d.groupby("coin")["fwd"].transform("mean")
    rr = {}
    for k, s in d.groupby("tr"):
        b, t = cl(s, "gap", "ex"); rr[k] = dict(n=len(s), b=b, t=t)
    for k, s in d.groupby("ag"):
        b, t = cl(s, "gap", "ex"); rr["ag " + k] = dict(n=len(s), b=b, t=t)
    for k, s in d.groupby("yr"):
        if len(s) > 50:
            b, t = cl(s, "gap", "ex"); rr[str(k)] = dict(n=len(s), b=b, t=t)
    out["h3 ex~gap clustered by group"] = pd.DataFrame(rr).T
    d1 = df[df.h == 1].copy()
    d1["ex"] = d1["fwd"] - d1.groupby("coin")["fwd"].transform("mean")
    rr = {}
    for k, s in d1.groupby("tr"):
        b, t = cl(s, "mkt", "ex"); rr[k] = dict(n=len(s), b=b, t=t)
    for k, s in d1.groupby("yr"):
        if len(s) > 50:
            b, t = cl(s, "mkt", "ex"); rr[str(k)] = dict(n=len(s), b=b, t=t)
    out["h1 ex~mkt clustered by group"] = pd.DataFrame(rr).T
    return out
