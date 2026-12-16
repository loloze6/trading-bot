def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            dn = (c.diff() < 0)
            share = (v * dn).rolling(10).sum() / v.rolling(10).sum()
            # standardised against own past 60 like the plan
            cen = share - 0.5
            z = (cen - cen.rolling(60, min_periods=20).mean()) / cen.rolling(60, min_periods=20).std()
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            n = len(b)
            for h in (1, 2, 3, 5):
                fwd = c.shift(-h) / c - 1
                for off in range(h):
                    for i in range(off, n, h):
                        if pd.isna(fwd.iloc[i]): continue
                        rows.append(dict(coin=coin, w=w, h=h, off=off, rc=bool(rc.iloc[i]),
                                         share=share.iloc[i], z=z.iloc[i], ret=fwd.iloc[i],
                                         yr=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                         day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows)
    drift = df[df.off == 0].groupby(["coin", "h"])["ret"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["ret"] - df["drift"]
    r = df[df.rc & df.share.notna()].copy()
    out = {}
    res = []
    for (h, off), g in r.groupby(["h", "off"]):
        rho = stats.spearmanr(g["share"], g["ex"])[0]
        gz = g[g.z.notna()]
        rz = stats.spearmanr(gz["z"], gz["ex"])[0]
        s = g[g.share > 0.5]
        # short side: -ex, day clustered
        d = (-s.groupby("day")["ex"].sum())
        t_short = d.mean() / (d.std() / np.sqrt(len(d))) if len(d) > 2 else np.nan
        dr = (-s.groupby("day")["ret"].sum())
        t_short_raw = dr.mean() / (dr.std() / np.sqrt(len(dr))) if len(dr) > 2 else np.nan
        res.append(dict(h=h, off=off, n=len(g), rho_share=rho, rho_z=rz, n_short=len(s), days=len(d),
                        short_unusual_pct=-s.ex.mean()*100, t_unusual=t_short,
                        short_total_pct=-s.ret.mean()*100, t_total=t_short_raw))
    out["short_side_by_h_offset"] = pd.DataFrame(res).round(4)
    # h=3 all offsets pooled: graded within share>0.5
    g3 = r[(r.h == 3)]
    g3s = g3[g3.share > 0.5].copy()
    g3s["bin"] = pd.cut(g3s.share, [0.5, 0.6, 0.7, 1.0])
    out["h3_short_bins"] = g3s.groupby("bin", observed=True).agg(n=("ex", "size"), ex_pct=("ex", lambda x: x.mean()*100), ret_pct=("ret", lambda x: x.mean()*100)).round(3)
    g3["bin"] = pd.cut(g3.share, [0, 0.3, 0.4, 0.5, 0.6, 0.7, 1.0])
    out["h3_all_bins"] = g3.groupby("bin", observed=True).agg(n=("ex", "size"), ex_pct=("ex", lambda x: x.mean()*100)).round(3)
    # h=3 offset 0 by window and coin
    g0 = r[(r.h == 3) & (r.off == 0)]
    res = []
    for w, g in g0.groupby("w"):
        if len(g) < 8: continue
        res.append(dict(w=w, n=len(g), rho=stats.spearmanr(g.share, g.ex)[0], hi_ex=g[g.share>0.5].ex.mean()*100, lo_ex=g[g.share<=0.5].ex.mean()*100))
    out["h3_by_window"] = pd.DataFrame(res).round(3)
    res = []
    for c, g in g0.groupby("coin"):
        if len(g) < 8: continue
        res.append(dict(coin=c, n=len(g), rho=stats.spearmanr(g.share, g.ex)[0], hi_ex=g[g.share>0.5].ex.mean()*100, lo_ex=g[g.share<=0.5].ex.mean()*100))
    out["h3_by_coin"] = pd.DataFrame(res).round(3)
    return out
