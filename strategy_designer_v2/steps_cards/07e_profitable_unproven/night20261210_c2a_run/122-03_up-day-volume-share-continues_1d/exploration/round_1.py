def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    grid = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            up = (c > c.shift(1)).astype(float)
            share = (v*up).rolling(10).sum() / v.rolling(10).sum()
            b["share"] = share
            b["r1"] = c.shift(-1)/c - 1
            pos = b["postRebalance_current_allocation"].astype(float)
            fc = b["forecast"].astype(float)
            volpos = np.where(fc > 0, (pos*10/fc).clip(0, 2), np.nan)
            ret20 = c/c.shift(20) - 1
            vrel = v.rolling(10).mean()/v.rolling(60).mean()
            for i in range(len(b)):
                rows.append((coin, w, i, b["timestamp"].iloc[i], b["regime_trend"].iloc[i], b["regime_agitation"].iloc[i],
                             pos.iloc[i], fc.iloc[i], volpos[i], b["r1"].iloc[i], share.iloc[i], ret20.iloc[i], vrel.iloc[i]))
            for h in (1, 3, 5, 10, 20):
                for i in range(0, len(b)-h, h):
                    grid.append((coin, w, h, b["regime_trend"].iloc[i], b["regime_agitation"].iloc[i],
                                 c.iloc[i+h]/c.iloc[i]-1, share.iloc[i], fc.iloc[i], ret20.iloc[i], vrel.iloc[i]))
    d = pd.DataFrame(rows, columns=["coin","w","i","ts","trend","agit","pos","fc","volpos","r1","share","ret20","vrel"])
    d["year"] = pd.to_datetime(d["ts"]).dt.year
    mu = d.groupby("coin")["r1"].mean()
    d["mu"] = d["coin"].map(mu)
    r = d[(d["trend"]=="rising") & d["r1"].notna()].copy()
    r["contrib"] = r["pos"]*r["r1"]; r["drift"] = r["pos"]*r["mu"]; r["hold"] = r["r1"]
    r["volhold"] = r["volpos"]*r["r1"]
    daily = r.groupby("ts")[["contrib","drift","hold","volhold"]].mean()
    sh = lambda s: s.mean()/s.std()*np.sqrt(365)
    out["book decomposition (bps/day)"] = pd.Series({"book mean": daily["contrib"].mean()*1e4, "market rise part": daily["drift"].mean()*1e4,
        "timing part": (daily["contrib"]-daily["drift"]).mean()*1e4, "book sharpe": sh(daily["contrib"]),
        "hold sharpe": sh(daily["hold"]), "vol-target hold (forecast removed) sharpe": sh(daily["volhold"].dropna()),
        "mean pos": r["pos"].mean(), "days": len(daily)})
    tot = r["contrib"].sum()
    g = r.groupby("coin").agg(n=("contrib","size"), share_of_gain=("contrib", lambda s: s.sum()/tot), mean_bps=("contrib", lambda s: s.mean()*1e4), hold_bps=("r1", lambda s: s.mean()*1e4))
    out["by coin"] = g
    out["by window"] = r.groupby("w").agg(n=("contrib","size"), share_of_gain=("contrib", lambda s: s.sum()/tot), hold_bps=("r1", lambda s: s.mean()*1e4))
    out["by agitation"] = r.groupby("agit").agg(n=("contrib","size"), share_of_gain=("contrib", lambda s: s.sum()/tot), mean_bps=("contrib", lambda s: s.mean()*1e4), hold_bps=("r1", lambda s: s.mean()*1e4), mean_pos=("pos","mean"))
    # top days
    srt = daily["contrib"].sort_values(ascending=False)
    out["share of book gain from best 10/30 days"] = f"{srt.iloc[:10].sum()/srt.sum():.2f} / {srt.iloc[:30].sum()/srt.sum():.2f} of {len(srt)} days"
    G = pd.DataFrame(grid, columns=["coin","w","h","trend","agit","ret","share","fc","ret20","vrel"])
    cm = G.groupby(["coin","h"])["ret"].mean().rename("cm")
    G = G.join(cm, on=["coin","h"]); G["ex"] = G["ret"]-G["cm"]
    res = []
    for (h, reg), s in G[G["trend"]=="rising"].groupby(["h","agit"]):
        for var in ["share","fc","ret20","vrel"]:
            q = s[[var,"ex"]].dropna()
            if len(q) > 30:
                lr = stats.linregress(q[var], q["ex"])
                res.append((h, reg, var, len(q), lr.slope/ (q[var].std() and 1/q[var].std()) if False else lr.slope*q[var].std(), lr.slope/lr.stderr))
    out["rising: slope (per 1 sd) and t by horizon/agitation"] = pd.DataFrame(res, columns=["h","agit","var","n","slope_1sd","t"])
    res2 = []
    for (h, tr), s in G.groupby(["h","trend"]):
        q = s[["share","ex"]].dropna()
        if len(q) > 30:
            lr = stats.linregress(q["share"], q["ex"]); res2.append((h, tr, len(q), lr.slope*q["share"].std(), lr.slope/lr.stderr, s["ex"].mean()))
    out["share slope by trend (all agitation)"] = pd.DataFrame(res2, columns=["h","trend","n","slope_1sd","t","mean_ex"])
    return out
