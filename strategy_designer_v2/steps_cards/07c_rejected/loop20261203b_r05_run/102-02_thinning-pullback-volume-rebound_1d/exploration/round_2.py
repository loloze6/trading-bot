def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [5, 7, 10]
    drift = {}
    rows = []
    for coin, wins in data["bars"].items():
        for h in H:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; v = b["volume"].values.astype(float)
            n = len(b); ts = pd.to_datetime(b["timestamp"])
            for i in range(20, n):
                win = c[i-9:i+1]
                hi_pos = i - 9 + int(np.argmax(win))
                k = i - hi_pos
                if k < 1: continue
                depth = c[i] / win.max() - 1
                pull_vol = np.nanmean(v[hi_pos+1:i+1])
                adv_vol = np.nanmean(v[max(0, hi_pos-9):hi_pos+1])
                base_vol = np.nanmean(v[max(0, i-29):i+1])
                d = dict(coin=coin, w=w, pos=i, rt=b["regime_trend"].iat[i], ra=b["regime_agitation"].iat[i],
                         depth=depth, k=k, ratio=np.log(pull_vol/adv_vol), rel30=np.log(pull_vol/base_vol),
                         year=ts.iat[i].year, day=ts.iat[i].floor("D"))
                for h in H:
                    d[f"ex{h}"] = (c[i+h]/c[i]-1-drift[(coin, h)]) if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    pb = df[(df.rt == "rising") & (df.ra == "calm")].copy()
    out = {}
    # slope t of excess on -ratio, per horizon and per grid offset (each grid non-overlapping), day-clustered
    def reg_t(g, var, y):
        s = g[[var, y, "day"]].dropna()
        if len(s) < 15: return (len(s), np.nan, np.nan)
        x = s[var].values - s[var].mean(); yy = s[y].values
        b = (x*yy).sum()/(x*x).sum(); a = yy.mean()
        e = yy - a - b*x
        sc = pd.Series(x*e).groupby(s["day"].values).sum().values
        se = np.sqrt((sc**2).sum())/(x*x).sum()
        return (len(s), b, b/se)
    res = {}
    for var in ["ratio", "rel30", "depth"]:
        for h in H:
            for off in range(h):
                g = pb[(pb.pos - off) % h == 0]
                n_, b_, t_ = reg_t(g, var, f"ex{h}")
                res[(var, h, off)] = {"n": n_, "slope": b_, "t": t_}
    r = pd.DataFrame(res).T
    out["slope_t_by_offset"] = r.groupby(level=[0, 1]).agg(
        n_mean=("n", "mean"), t_mean=("t", "mean"), t_min=("t", "min"), t_max=("t", "max"),
        share_neg=("t", lambda s: (s < 0).mean()))
    # light vs heavy (ratio below/above 0) on all grids, mean excess, by horizon
    for h in [5, 10]:
        tab = {}
        for off in range(h):
            g = pb[((pb.pos - off) % h == 0) & pb[f"ex{h}"].notna()]
            for lab, gg in [("light", g[g.ratio < 0]), ("heavy", g[g.ratio >= 0])]:
                tab[(off, lab)] = gg[f"ex{h}"].mean()
        t2 = pd.Series(tab).unstack()
        t2["light_minus_heavy"] = t2["light"] - t2["heavy"]
        out[f"light_heavy_ex{h}_by_offset_pct"] = 100 * t2
    # ratio tercile on all bars (overlapping, info only) by coin and year for h10
    pb["lt"] = pd.qcut(pb.ratio, 3, labels=["light", "mid", "heavy"])
    out["ex10_tercile_by_coin_pct_allbars"] = 100 * pb.groupby(["coin", "lt"]).ex10.mean().unstack()
    out["ex10_tercile_by_year_pct_allbars"] = 100 * pb.groupby(["year", "lt"]).ex10.mean().unstack()
    out["ex5_tercile_by_coin_pct_allbars"] = 100 * pb.groupby(["coin", "lt"]).ex5.mean().unstack()
    out["ex10_tercile_counts"] = pb.groupby(["coin", "lt"]).size().unstack()
    # depth halves x ratio terciles, h10 all bars
    pb["shallow"] = pb.depth > pb.depth.median()
    out["ex10_shallow_x_tercile_pct"] = 100 * pb.groupby(["shallow", "lt"]).ex10.mean().unstack()
    out["n_days_pb"] = pb.day.nunique()
    return out
