def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    # coin mean daily log-free simple returns over all windows (for drift per horizon use grid means)
    def grid(h):
        g = []
        for c in bars:
            for w, b in bars[c].items():
                cl = b["close"].values; n = len(cl); lr = np.log(cl)
                for t in range(0, n, h):
                    if t + h >= n: continue
                    rec = {"coin": c, "w": w, "day": pd.Timestamp(b["timestamp"].iloc[t]).floor("D"),
                           "reg": b["regime_trend"].iloc[t], "agi": b["regime_agitation"].iloc[t],
                           "f": cl[t+h]/cl[t]-1}
                    if t >= 28:
                        rec["ret28"] = cl[t]/cl[t-28]-1
                        rec["er"] = abs(lr[t]-lr[t-28]) / np.abs(np.diff(lr[t-28:t+1])).sum()
                        rec["sd28"] = np.std(np.diff(lr[t-28:t+1]))
                    if t >= 14:
                        rec["ret14"] = cl[t]/cl[t-14]-1
                    g.append(rec)
        g = pd.DataFrame(g)
        drift = g.groupby("coin")["f"].mean()
        g["fx"] = g["f"] - g["coin"].map(drift)
        return g
    def clus_slope(df, x):
        df = df.dropna(subset=[x, "fx"])
        if len(df) < 20: return pd.Series({"n": len(df), "slope": np.nan, "t": np.nan})
        X = df[x].values; y = df["fx"].values
        xm = X - X.mean(); b = (xm*y).sum()/(xm**2).sum(); a = y.mean()-b*X.mean()
        res = y - a - b*X
        sc = pd.Series(xm*res).groupby(df["day"].values).sum()
        G = len(sc); var = (sc**2).sum()/((xm**2).sum()**2)*G/(G-1)
        return pd.Series({"n": len(df), "days": G, "slope": b, "t": b/np.sqrt(var)})
    res = {}; res2 = {}
    for h in (3, 7, 14, 28):
        g = grid(h)
        gr = g[g.reg == "rising"].copy()
        gr["ret28_z"] = gr["ret28"]/gr["sd28"]/np.sqrt(28)   # rise scaled by own swing
        res[f"h{h}_ret28"] = clus_slope(gr, "ret28")
        res[f"h{h}_ret28_swingscaled"] = clus_slope(gr, "ret28_z")
        res[f"h{h}_er_signed"] = clus_slope(gr.assign(ers=np.sign(gr.ret28)*gr.er), "ers")
        res[f"h{h}_ret14"] = clus_slope(gr, "ret14")
        for a in ("agitated", "calm"):
            res2[f"h{h}_{a}_ret28"] = clus_slope(gr[gr.agi == a], "ret28")
        # all regimes ret28
        res2[f"h{h}_allreg_ret28"] = clus_slope(g, "ret28")
        res2[f"h{h}_falling_ret28"] = clus_slope(g[g.reg == "falling"], "ret28")
    out["rising_slopes"] = pd.DataFrame(res).T
    out["subregime_slopes"] = pd.DataFrame(res2).T
    # residual effect of ER given ret28 at h=7 and 14, in rising, up only
    for h in (7, 14):
        g = grid(h); gr = g[(g.reg == "rising") & (g.ret28 > 0)].dropna(subset=["er", "ret28", "fx"])
        X = np.column_stack([np.ones(len(gr)), gr.ret28, gr.er])
        bcoef, *_ = np.linalg.lstsq(X, gr.fx.values, rcond=None)
        r = gr.fx.values - X@bcoef
        XtXi = np.linalg.inv(X.T@X)
        sc = pd.DataFrame(X*r[:, None]).groupby(gr["day"].values).sum().values
        V = XtXi@(sc.T@sc)@XtXi
        out[f"h{h}_up_multi"] = pd.DataFrame({"coef": bcoef, "t": bcoef/np.sqrt(np.diag(V))}, index=["const", "ret28", "er"])
    # book: calm vs agitated decomposition on rising days
    rows = []; cmd = {}
    for c in bars:
        allr = []
        for w, b in bars[c].items():
            b = b.copy(); b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d = b.groupby("day").last(); r = d["close"].pct_change(); allr.append(r.dropna())
            rows.append(pd.DataFrame({"coin": c, "r": r, "pos": d["postRebalance_current_allocation"].shift(1),
                                      "reg": d["regime_trend"].shift(1), "agi": d["regime_agitation"].shift(1),
                                      "br": d["postRebalance_total_value"].pct_change()}).dropna(subset=["r", "pos", "br"]))
        cmd[c] = pd.concat(allr).mean()
    cd = pd.concat(rows); cd = cd[cd.reg == "rising"]
    cd["mkt"] = cd.pos*cd.coin.map(cmd); cd["timing"] = cd.br - cd.mkt
    out["book_by_agi_bps"] = cd.groupby("agi").agg(n=("br", "size"), br=("br", lambda x: x.mean()*1e4),
        mkt=("mkt", lambda x: x.mean()*1e4), timing=("timing", lambda x: x.mean()*1e4),
        t_timing=("timing", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))))
    out["book_by_coin_timing_bps"] = cd.groupby("coin").agg(mkt=("mkt", lambda x: x.mean()*1e4),
        timing=("timing", lambda x: x.mean()*1e4))
    return out
