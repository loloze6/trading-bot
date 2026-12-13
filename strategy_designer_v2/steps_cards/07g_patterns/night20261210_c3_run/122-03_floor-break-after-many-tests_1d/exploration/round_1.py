def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            b["fwd5"] = c.shift(-5)/c - 1
            b["fwd1"] = c.shift(-1)/c - 1
            b["r1"] = c/c.shift(1) - 1
            b["r5"] = c/c.shift(5) - 1
            b["r20"] = c/c.shift(20) - 1
            b["lo20"] = l.shift(1).rolling(20).min()
            b["hi20"] = h.shift(1).rolling(20).max()
            b["dist_lo"] = c/b["lo20"] - 1
            b["dist_hi"] = c/b["hi20"] - 1
            rng = (h-l).replace(0,np.nan)
            b["clv"] = (c-l)/rng
            b["rngpct"] = (h-l)/c
            b["vol20"] = b["r1"].rolling(20).std()
            b["rng_rel"] = b["rngpct"]/b["rngpct"].shift(1).rolling(20).mean()
            b["vol_rel"] = b["volume"]/b["volume"].shift(1).rolling(20).mean()
            b["upstreak"] = (b["r1"]>0).astype(int)
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["grid"] = (np.arange(len(b)) % 5 == 0)
            b["rc"] = (b["regime_trend"]=="rising") & (b["regime_agitation"]=="calm")
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    rc = df[df["rc"] & df["grid"] & df["fwd5"].notna()].copy()
    drift = df[df["grid"] & df["fwd5"].notna()].groupby("coin")["fwd5"].mean()
    rc["un"] = rc["fwd5"] - rc["coin"].map(drift)
    out = {}
    out["n_rc_grid"] = len(rc)
    out["rc_mean_un"] = float(rc["un"].mean())
    def grp(col, q=5):
        s = rc.dropna(subset=[col])
        s = s.assign(bin=pd.qcut(s[col], q, duplicates="drop"))
        g = s.groupby("bin")["un"].agg(["count","mean","std"])
        g["t"] = g["mean"]/(g["std"]/np.sqrt(g["count"]))
        rs = stats.spearmanr(s[col], s["un"])
        return g.round(4), rs
    for col in ["r1","r5","r20","dist_lo","dist_hi","clv","rngpct","rng_rel","vol_rel","vol20"]:
        g, rs = grp(col)
        out["q_"+col] = g
        out["rho_"+col] = f"rho {rs.correlation:.3f} p {rs.pvalue:.3f}"
    g = rc.groupby("wd")["un"].agg(["count","mean"]); out["weekday"] = g.round(4)
    g = rc.groupby("yr")["un"].agg(["count","mean"]); out["year"] = g.round(4)
    g = rc.groupby("coin")["un"].agg(["count","mean"]); out["coin"] = g.round(4)
    # daily (all rc bars) 1-day: after big up/down days
    a = df[df["rc"] & df["fwd1"].notna()].copy()
    a["b"] = pd.qcut(a["r1"], 10, duplicates="drop")
    g = a.groupby("b")["fwd1"].agg(["count","mean","std"]); g["t"]=g["mean"]/(g["std"]/np.sqrt(g["count"]))
    out["rc_fwd1_by_r1_dec"] = g.round(4)
    return out
