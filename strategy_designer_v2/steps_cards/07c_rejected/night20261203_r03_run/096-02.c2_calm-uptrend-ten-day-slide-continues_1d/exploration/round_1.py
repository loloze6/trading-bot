def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10, 15]
    out = {}
    # coin drift per horizon, non-overlapping, all windows
    drift = {}
    usual = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rs.extend(cl[idx + h] / cl[idx] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
            usual[(c, h)] = np.std(rs, ddof=1) if len(rs) > 2 else np.nan
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"]
            r10 = cl / cl.shift(10) - 1
            sc = r10 / r10.abs().rolling(90, min_periods=60).mean()
            r1 = cl / cl.shift(1) - 1
            d_sc = r1 / r1.abs().rolling(90, min_periods=60).mean()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            clpos = (b["close"] - b["low"]) / rng
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for i in range(n):
                rec = dict(coin=c, win=w, i=i, sc=sc.iloc[i], dsc=d_sc.iloc[i], clpos=clpos.iloc[i],
                           rc=bool(rc.iloc[i]), ra=bool(ra.iloc[i]), year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                           pos=b["postRebalance_current_allocation"].iloc[i])
                for h in H:
                    if i % h == 0 and i + h < n:
                        rec[f"u{h}"] = cl.iloc[i + h] / cl.iloc[i] - 1 - drift[(c, h)]
                        rec[f"s{h}"] = rec[f"u{h}"] / usual[(c, h)]
                    else:
                        rec[f"u{h}"] = np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)

    def summ(sub, h):
        x = sub[f"u{h}"].dropna()
        if len(x) < 3:
            return pd.Series({"n": len(x), "mean_unusual": np.nan, "t": np.nan})
        return pd.Series({"n": len(x), "mean_unusual": x.mean(), "t": x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))})

    # 1. rising calm, scaled 10-day return bins, per horizon (long-direction unusual move)
    rc = df[df.rc].copy()
    rc["scbin"] = pd.cut(rc["sc"], [-99, -1.5, -1, -0.5, 0, 0.5, 1, 99])
    res = []
    for h in H:
        g = rc.groupby("scbin", observed=True).apply(lambda s: summ(s, h))
        g["h"] = h
        res.append(g.reset_index())
    out["rc_by_sc10_bin_long_unusual"] = pd.concat(res)
    # 2. same in rising agitated
    ra = df[df.ra].copy()
    ra["scbin"] = pd.cut(ra["sc"], [-99, -1, 0, 99])
    res = []
    for h in [5, 15]:
        g = ra.groupby("scbin", observed=True).apply(lambda s: summ(s, h)); g["h"] = h
        res.append(g.reset_index())
    out["ra_by_sc10_bin"] = pd.concat(res)
    # 3. brief's situation: wide down day closing near low, rising calm
    rc["wide_low"] = (rc["dsc"] <= -2) & (rc["clpos"] <= 0.3)
    res = []
    for h in H:
        g = rc.groupby("wide_low").apply(lambda s: summ(s, h)); g["h"] = h
        res.append(g.reset_index())
    out["rc_wide_low_day"] = pd.concat(res)
    # graded: daily scaled return bins
    rc["dbin"] = pd.cut(rc["dsc"], [-99, -3, -2, -1, 0, 1, 2, 99])
    res = []
    for h in [3, 5, 10]:
        g = rc.groupby("dbin", observed=True).apply(lambda s: summ(s, h)); g["h"] = h
        res.append(g.reset_index())
    out["rc_by_daily_scaled_bin"] = pd.concat(res)
    # spearman within rc, sc vs future
    sp = {}
    for h in H:
        s = rc[["sc", f"u{h}"]].dropna()
        r, p = stats.spearmanr(s["sc"], s[f"u{h}"])
        sp[h] = (len(s), r, p)
    out["rc_spearman_sc10_vs_future_long"] = pd.DataFrame(sp, index=["n", "rho", "p"]).T
    # 4. falls <= -1 in rc, by coin and year at h=15 and h=5
    f = rc[rc.sc <= -1]
    out["rc_fall_by_coin"] = pd.concat({h: f.groupby("coin").apply(lambda s: summ(s, h)) for h in [5, 15]})
    out["rc_fall_by_year_h15"] = f.groupby("year").apply(lambda s: summ(s, 15))
    out["share_rc_days"] = float(df.rc.mean())
    return out
