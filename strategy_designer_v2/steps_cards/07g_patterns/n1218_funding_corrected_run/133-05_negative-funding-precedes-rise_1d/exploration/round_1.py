def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    drows = []
    for coin, wins in data["bars"].items():
        # coin drift over all windows, 5-bar grid
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - 5, 5):
                allr.append(c[i+5]/c[i]-1)
        drift = np.mean(allr) if allr else 0.0
        sd = np.std(allr, ddof=1) if len(allr) > 2 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            f = b["funding_rate"].astype(float)
            fz = (f - f.rolling(60, min_periods=20).mean()) / f.rolling(60, min_periods=20).std()
            r1 = c.pct_change()
            vol20 = r1.rolling(20, min_periods=10).std()
            z1 = r1 / vol20.shift(1)
            ret5p = c / c.shift(5) - 1
            hi = b["high"]; lo = b["low"]
            pos = (c - lo) / (hi - lo)
            wd = pd.to_datetime(b["timestamp"]).dt.weekday
            for i in range(0, len(b) - 5, 5):
                fwd = c.iloc[i+5]/c.iloc[i]-1
                rows.append(dict(coin=coin, w=w, ts=str(b["timestamp"].iloc[i])[:10],
                                 fz=fz.iloc[i], f=f.iloc[i], z1=z1.iloc[i], r5p=ret5p.iloc[i],
                                 pos=pos.iloc[i], tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                 ex=(fwd-drift)/sd, fwd=fwd, alloc=b["postRebalance_current_allocation"].iloc[i]))
            for i in range(1, len(b)-1):
                drows.append(dict(wd=wd.iloc[i], nxt=r1.iloc[i+1], z1=z1.iloc[i], tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i], f=f.iloc[i]))
    d = pd.DataFrame(rows); dd = pd.DataFrame(drows)
    out = {}
    def grp(df, key):
        g = df.groupby(key)["ex"]
        r = pd.DataFrame({"n": g.size(), "mean_ex_sd": g.mean(), "t": g.mean()/(g.std()/np.sqrt(g.size())), "fwd_mean": df.groupby(key)["fwd"].mean()})
        return r.round(4)
    d1 = d.dropna(subset=["fz"]).copy()
    d1["fzq"] = pd.qcut(d1["fz"], 5, labels=False)
    out["funding z quintile -> 5d excess (in usual moves)"] = grp(d1, "fzq")
    d1["fsign"] = np.sign(d1["f"])
    out["funding sign"] = grp(d1, "fsign")
    d2 = d.dropna(subset=["z1"]).copy()
    d2["z1q"] = pd.qcut(d2["z1"], 5, labels=False)
    out["last day move z quintile"] = grp(d2, "z1q")
    d3 = d.dropna(subset=["r5p"]).copy()
    d3["r5q"] = pd.qcut(d3["r5p"], 5, labels=False)
    out["past 5d return quintile"] = grp(d3, "r5q")
    d4 = d.dropna(subset=["pos"]).copy()
    d4["posq"] = pd.qcut(d4["pos"], 5, labels=False)
    out["close position in day range quintile"] = grp(d4, "posq")
    d["reg"] = d["tr"] + " " + d["ag"]
    out["regime"] = grp(d, "reg")
    # funding z by regime: corr fz vs ex
    res = []
    for reg, g in d1.assign(reg=d1["tr"]+" "+d1["ag"]).groupby("reg"):
        if len(g) > 20:
            r, p = stats.pearsonr(g["fz"], g["ex"]); res.append((reg, len(g), round(r,3), round(p,3)))
    out["corr fz vs excess by regime"] = pd.DataFrame(res, columns=["reg","n","r","p"])
    res = []
    for reg, g in d2.assign(reg=d2["tr"]+" "+d2["ag"]).groupby("reg"):
        if len(g) > 20:
            r, p = stats.pearsonr(g["z1"], g["ex"]); res.append((reg, len(g), round(r,3), round(p,3)))
    out["corr last-day z vs excess by regime"] = pd.DataFrame(res, columns=["reg","n","r","p"])
    res = []
    for reg, g in d3.assign(reg=d3["tr"]+" "+d3["ag"]).groupby("reg"):
        if len(g) > 20:
            r, p = stats.pearsonr(g["r5p"], g["ex"]); res.append((reg, len(g), round(r,3), round(p,3)))
    out["corr past5d vs excess by regime"] = pd.DataFrame(res, columns=["reg","n","r","p"])
    g = dd.dropna(subset=["nxt"]).groupby("wd")["nxt"]
    out["weekday next-day return"] = pd.DataFrame({"n": g.size(), "mean": g.mean(), "t": g.mean()/(g.std()/np.sqrt(g.size()))}).round(5)
    # book daily by window
    bk = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            bk.append(x.assign(coin=coin, w=w))
    bk = pd.concat(bk)
    b = bk.groupby(["w", "day"])[["book_return", "coin_return"]].mean().reset_index()
    gw = b.groupby("w")
    out["book by window"] = pd.DataFrame({"days": gw.size(), "book_mean_bps": gw["book_return"].mean()*1e4, "hold_mean_bps": gw["coin_return"].mean()*1e4}).round(2)
    return out
