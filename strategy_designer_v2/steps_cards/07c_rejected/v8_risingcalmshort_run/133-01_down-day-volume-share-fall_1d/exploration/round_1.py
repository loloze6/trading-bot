def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    # coin mean returns per horizon over all windows (non-overlapping grid)
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            dn = (c.diff() < 0)
            dv = (v * dn).rolling(10).sum(); tv = v.rolling(10).sum()
            share = dv / tv
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            n = len(b)
            for h in (1, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                grid = (np.arange(n) % h == 0)
                for i in np.where(grid)[0]:
                    if pd.isna(fwd.iloc[i]): continue
                    rows.append(dict(coin=coin, w=w, h=h, rc=bool(rc.iloc[i]),
                                     share=share.iloc[i], ret=fwd.iloc[i],
                                     yr=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     day=str(b["timestamp"].iloc[i])[:10]))
    df = pd.DataFrame(rows)
    drift = df.groupby(["coin", "h"])["ret"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["ret"] - df["drift"]
    out = {}
    r = df[df.rc & df.share.notna()].copy()
    # quintile of share within rising calm, per horizon
    r["q"] = r.groupby("h")["share"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["by_h_quintile_mean_excess_pct"] = (r.groupby(["h", "q"])["ex"].mean().unstack() * 100).round(3)
    out["by_h_quintile_n"] = r.groupby(["h", "q"])["ex"].size().unstack()
    res = []
    for h, g in r.groupby("h"):
        rho, p = stats.spearmanr(g["share"], g["ex"])
        hi = g[g.share > 0.5]["ex"]; lo = g[g.share <= 0.5]["ex"]
        t = stats.ttest_ind(hi, lo, equal_var=False).statistic
        res.append(dict(h=h, n=len(g), spearman=rho, p=p, mean_hi_pct=hi.mean()*100, mean_lo_pct=lo.mean()*100, welch_t_hi_minus_lo=t))
    out["corr_share_vs_excess"] = pd.DataFrame(res).round(4)
    # outside rising calm, h=1 and 5
    o = df[(~df.rc) & df.share.notna()]
    res = []
    for h, g in o.groupby("h"):
        rho, p = stats.spearmanr(g["share"], g["ex"])
        res.append(dict(h=h, n=len(g), spearman=rho, p=p))
    out["outside_rc_corr"] = pd.DataFrame(res).round(4)
    # per coin h=1 and h=5 in rising calm
    res = []
    for (coin, h), g in r[r.h.isin([1, 5])].groupby(["coin", "h"]):
        if len(g) < 10: continue
        rho, p = stats.spearmanr(g["share"], g["ex"])
        res.append(dict(coin=coin, h=h, n=len(g), spearman=rho, mean_ex_pct=g.ex.mean()*100))
    out["per_coin"] = pd.DataFrame(res).round(4)
    res = []
    for (yr), g in r[r.h == 1].groupby("yr"):
        if len(g) < 10: continue
        rho, p = stats.spearmanr(g["share"], g["ex"])
        res.append(dict(yr=yr, n=len(g), spearman=rho, mean_ex_pct=g.ex.mean()*100, mean_ret_pct=g.ret.mean()*100))
    out["per_year_h1"] = pd.DataFrame(res).round(4)
    # rising calm raw returns per horizon
    out["rc_raw_mean_ret_pct"] = (r.groupby("h")[["ret", "ex"]].mean() * 100).round(3)
    return out
