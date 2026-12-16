def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True).copy()
            c = df["close"]; v = df["volume"]
            down = (c.diff() < 0).astype(float)
            dv = (v * down).rolling(10).sum(); tv = v.rolling(10).sum()
            df["share"] = dv / tv
            df["ret10"] = c / c.shift(10) - 1
            sh60m = df["share"].rolling(60, min_periods=20).mean()
            sh60s = df["share"].rolling(60, min_periods=20).std()
            df["share_z"] = (df["share"] - sh60m) / sh60s
            df["rc"] = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            df["coin"] = coin; df["win"] = w; df["pos"] = np.arange(len(df))
            df["year"] = pd.to_datetime(df["timestamp"]).dt.year
            df["day"] = pd.to_datetime(df["timestamp"]).dt.floor("D")
            for h in (1, 3, 5, 10):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df[["coin","win","pos","year","day","share","share_z","ret10","rc","f1","f3","f5","f10","forecast"]])
    A = pd.concat(rows, ignore_index=True)
    out = {}
    def grid(h):
        g = A[(A["pos"] % h == 0) & A[f"f{h}"].notna()].copy()
        drift = g.groupby("coin")[f"f{h}"].agg(["mean","std"])
        g["ex"] = g[f"f{h}"] - g["coin"].map(drift["mean"])
        g["usual"] = g["coin"].map(drift["std"])
        return g
    summ = []
    for h in (1, 3, 5, 10):
        g = grid(h)
        s = g[g["rc"] & (g["ret10"] > 0) & g["share"].notna()].copy()
        r, p = stats.spearmanr(s["share"], s["ex"])
        rz = stats.spearmanr(s["share_z"].fillna(0), s["ex"])[0]
        s["q"] = pd.qcut(s["share"], 3, labels=["low","mid","high"])
        m = s.groupby("q", observed=True)["ex"].mean()
        hi = s[s["q"]=="high"]["ex"]; lo = s[s["q"]=="low"]["ex"]
        t = stats.ttest_ind(hi, lo, equal_var=False).statistic
        summ.append({"h": h, "n": len(s), "days": s["day"].nunique(), "spearman_share_ex": r, "p": p,
                     "spearman_z_ex": rz, "ex_low%": 100*m.get("low"), "ex_mid%": 100*m.get("mid"),
                     "ex_high%": 100*m.get("high"), "t_high_minus_low": t,
                     "ex_all%": 100*s["ex"].mean(), "t_all": s["ex"].mean()/(s["ex"].std()/np.sqrt(len(s)))})
        if h in (1, 5):
            # all rising calm, any ret10
            s2 = g[g["rc"] & g["share"].notna()].copy()
            s2["q"] = pd.qcut(s2["share"], 5, labels=False)
            out[f"h{h} rc all ret10: by share quintile"] = s2.groupby("q").agg(n=("ex","size"), ex_mean_pct=("ex", lambda x: 100*x.mean()),
                                                                                 t=("ex", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))),
                                                                                 share_mean=("share","mean"))
            s2["r10pos"] = s2["ret10"] > 0
            s2["hi"] = s2["share"] > s2["share"].median()
            out[f"h{h} rc: ret10>0 x share>median"] = s2.groupby(["r10pos","hi"]).agg(n=("ex","size"), ex_mean_pct=("ex", lambda x: 100*x.mean()),
                                                                                    t=("ex", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))))
    out["summary by horizon (rc, ret10>0)"] = pd.DataFrame(summ)
    g = grid(5)
    s = g[g["rc"] & (g["ret10"] > 0) & g["share"].notna()].copy()
    s["hi"] = s["share"] > s["share"].median()
    out["h5 by coin: ex% hi vs lo share"] = s.groupby(["coin","hi"])["ex"].agg(["size", lambda x: 100*x.mean()]).unstack()
    out["h5 by year: ex% hi vs lo share"] = s.groupby(["year","hi"])["ex"].agg(["size", lambda x: 100*x.mean()]).unstack()
    # non-rc comparison
    o = g[~g["rc"] & (g["ret10"] > 0) & g["share"].notna()]
    out["h5 not rc spearman share vs ex"] = float(stats.spearmanr(o["share"], o["ex"])[0])
    out["h5 not rc n"] = len(o)
    out["rc share of bars"] = float(A["rc"].mean())
    return out
