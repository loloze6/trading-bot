def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    # coin mean daily return over all windows
    for coin, wins in bars.items():
        allr = []
        for w, df in wins.items():
            c = df["close"].astype(float).values
            allr.append(c[1:]/c[:-1]-1)
        mu = np.nanmean(np.concatenate(allr)) if allr else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            r = c.pct_change()
            s20 = r.rolling(20, min_periods=20).std()
            z = r / s20
            for h in (1, 2, 3, 5):
                df[f"f{h}"] = c.shift(-h)/c - 1
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(df)),
                "day": pd.to_datetime(df["timestamp"]).dt.floor("D"),
                "z": z, "ag": df["regime_agitation"], "tr": df["regime_trend"],
                "fc": df["forecast"].astype(float),
                "f1": df["f1"], "f2": df["f2"], "f3": df["f3"], "f5": df["f5"],
            })
            d["mu"] = mu
            d["year"] = d["day"].dt.year
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["x1"] = D["f1"] - D["mu"]
    def tday(sub, col="x1"):
        s = sub.dropna(subset=[col])
        g = s.groupby("day")[col].sum()
        n = s.groupby("day")[col].count().sum()
        m = s[col].mean()
        if len(g) < 3: return (len(s), m, np.nan)
        # t of mean with day clustering
        se = np.sqrt((g - g.index.map(lambda _: 0)).pow(2).sum()) / len(s) if False else None
        dev = s[col] - m
        gd = dev.groupby(s["day"]).sum()
        se = np.sqrt((gd**2).sum() * len(gd)/(len(gd)-1)) / len(s)
        return (len(s), m, m/se)
    out = {}
    # z bins by agitation
    D["zb"] = pd.cut(D["z"], [-np.inf, -2.5, -1.5, -0.75, 0, 0.75, 1.5, 2.5, np.inf])
    res = []
    for ag in ["agitated", "calm"]:
        for b, sub in D[D["ag"] == ag].groupby("zb", observed=True):
            n, m, t = tday(sub)
            res.append([ag, str(b), n, m*100, t])
    out["next-day excess by z bin and agitation (%)"] = pd.DataFrame(res, columns=["ag","zbin","n","mean%","t"])
    A = D[(D["ag"] == "agitated") & (D["z"] < 0)]
    res = []
    for tr, sub in A.groupby("tr"):
        n, m, t = tday(sub); 
        sl = stats.linregress(-sub.dropna(subset=["x1"])["z"], sub.dropna(subset=["x1"])["x1"]) if n > 5 else None
        res.append([tr, n, m*100, t, sl.slope*100 if sl else np.nan, sl.rvalue*np.sqrt(n-2)/np.sqrt(1-sl.rvalue**2) if sl else np.nan])
    out["agitated falls by trend"] = pd.DataFrame(res, columns=["trend","n","mean%","t","slope%/z","t_slope_naive"])
    res = []
    for k, sub in A.groupby("coin"):
        n, m, t = tday(sub); res.append([k, n, m*100, t])
    out["agitated falls by coin"] = pd.DataFrame(res, columns=["coin","n","mean%","t"])
    res = []
    for k, sub in A.groupby("win"):
        n, m, t = tday(sub); res.append([k, n, m*100, t])
    out["agitated falls by window"] = pd.DataFrame(res, columns=["win","n","mean%","t"])
    # horizons, non-overlapping grid, agitated, deep falls z<-1.5 vs all falls
    res = []
    for h in (1, 2, 3, 5):
        G = D[(D["pos"] % h == 0)].copy()
        G["xh"] = G[f"f{h}"] - G["mu"]*h
        for lab, sub in [("ag fall z<-1.5", G[(G.ag=="agitated")&(G.z<-1.5)]),
                         ("ag fall all", G[(G.ag=="agitated")&(G.z<0)]),
                         ("ag rise z>1.5", G[(G.ag=="agitated")&(G.z>1.5)]),
                         ("all fall z<-1.5", G[G.z<-1.5])]:
            n, m, t = tday(sub, "xh"); res.append([h, lab, n, m*100, t])
    out["horizons (excess %)"] = pd.DataFrame(res, columns=["h","group","n","mean%","t"])
    return out
