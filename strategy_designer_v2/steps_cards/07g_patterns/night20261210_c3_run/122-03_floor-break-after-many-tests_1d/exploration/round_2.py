def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            b["r1"] = c/c.shift(1)-1
            for H in (3,5,10):
                b[f"fwd{H}"] = c.shift(-H)/c-1
            b["hi20"] = h.shift(1).rolling(20).max()
            b["hi10"] = h.shift(1).rolling(10).max()
            b["lo20"] = l.shift(1).rolling(20).min()
            b["dist_hi"] = c/b["hi20"]-1
            b["dist_hi10"] = c/b["hi10"]-1
            b["vol20"] = b["r1"].rolling(20).std()
            b["dh_z"] = b["dist_hi"]/(b["vol20"]*np.sqrt(20))
            b["r20"] = c/c.shift(20)-1
            b["brk"] = c < b["lo20"]
            b["pos"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["rc"] = (b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")
            b["coin"]=coin; b["win"]=w
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    for H in (3,5,10):
        g = df[(df["pos"]%H==0)&df[f"fwd{H}"].notna()]
        drift = g.groupby("coin")[f"fwd{H}"].mean()
        rc = g[g["rc"]].copy()
        rc["un"] = -(rc[f"fwd{H}"]-rc["coin"].map(drift))  # short-signed
        for col in ["dist_hi","dh_z","dist_hi10","r20"]:
            s = rc.dropna(subset=[col]).copy()
            s["bin"] = pd.qcut(s[col],5,labels=False,duplicates="drop")
            res = []
            for k, gg in s.groupby("bin"):
                d = gg.groupby("day")["un"].sum()
                dev = (gg["un"]-gg["un"].mean())
                dd = dev.groupby(gg["day"]).sum()
                se = np.sqrt((dd**2).sum())/len(gg)
                res.append([k,len(gg),gg["un"].mean(),gg["un"].mean()/se if se>0 else np.nan, gg[col].min(), gg[col].max()])
            r = pd.DataFrame(res,columns=["bin","n","short_un","t_day","lo","hi"]).round(4)
            rs = stats.spearmanr(s[col], s["un"])
            out[f"H{H}_{col}"] = r
            out[f"H{H}_{col}_rho"] = f"rho {rs.correlation:.3f} p {rs.pvalue:.4f} n {len(s)}"
    # H5 bottom quintile dist_hi: by coin, year, window-half
    g = df[(df["pos"]%5==0)&df["fwd5"].notna()]
    drift = g.groupby("coin")["fwd5"].mean()
    rc = g[g["rc"]].dropna(subset=["dist_hi"]).copy()
    rc["un"] = -(rc["fwd5"]-rc["coin"].map(drift))
    q = rc["dist_hi"].quantile(0.4)
    low = rc[rc["dist_hi"]<=q]
    out["deep40_by_coin"] = low.groupby("coin")["un"].agg(["count","mean"]).round(4)
    out["deep40_by_year"] = low.groupby("yr")["un"].agg(["count","mean"]).round(4)
    out["deep40_share_pos"] = float((low["un"]>0).mean())
    out["deep40_median"] = float(low["un"].median())
    # by coin rho
    out["rho_by_coin"] = rc.groupby("coin").apply(lambda x: pd.Series({"n":len(x),"rho":stats.spearmanr(x["dist_hi"],x["un"]).correlation if len(x)>5 else np.nan})).round(3)
    # floor breaks in rc: all bars, 5d
    br = df[df["rc"]&df["brk"]&df["fwd5"].notna()]
    out["breaks_all_bars"] = f"n {len(br)} mean fwd5 {br['fwd5'].mean():.4f}"
    return out
