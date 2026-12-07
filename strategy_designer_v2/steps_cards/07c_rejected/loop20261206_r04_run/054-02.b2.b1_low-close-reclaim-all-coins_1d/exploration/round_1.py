def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            lo, hi, cl, op = b["low"], b["high"], b["close"], b["open"]
            prior_min = lo.shift(1).rolling(30, min_periods=30).min()
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            pierce = (lo < prior_min) & (cl >= prior_min)
            breakdown = cl < prior_min
            rng = (hi - lo).replace(0, np.nan)
            loc_low = (hi - cl) / rng  # 1 = close at low
            depth = (prior_min - lo) / prior_min
            reclaim = (cl - prior_min) / prior_min
            ret1 = cl.pct_change()
            r20 = cl / cl.shift(20) - 1
            for i in range(len(b)):
                if not fa.iloc[i] or np.isnan(prior_min.iloc[i]):
                    continue
                d = {"coin": coin, "win": w, "i": i, "pierce": bool(pierce.iloc[i]),
                     "brk": bool(breakdown.iloc[i]), "loc": loc_low.iloc[i],
                     "depth": depth.iloc[i], "reclaim": reclaim.iloc[i], "ret1": ret1.iloc[i],
                     "r20": r20.iloc[i], "year": b["timestamp"].iloc[i].year if hasattr(b["timestamp"].iloc[i], "year") else pd.to_datetime(b["timestamp"].iloc[i]).year,
                     "day": str(pd.to_datetime(b["timestamp"].iloc[i]).date())}
                for h in (1, 2, 3, 5, 10):
                    d[f"f{h}"] = cl.iloc[i + h] / cl.iloc[i] - 1 if i + h < len(b) else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    # drift per coin per horizon over all windows, non-overlapping grid
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (1, 2, 3, 5, 10):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for k in range(0, len(c) - h, h):
                    rs.append(c[k + h] / c[k] - 1)
            drift[(coin, h)] = np.mean(rs)
    for h in (1, 2, 3, 5, 10):
        df[f"u{h}"] = df[f"f{h}"] - df["coin"].map(lambda c: drift[(c, h)])
    out = {}
    out["n fa days, pierces, breakdowns"] = pd.Series({"fa_days": len(df), "pierce": int(df.pierce.sum()), "brk_close": int(df.brk.sum())})

    def dedup(sub, h):
        keep = []
        last = {}
        for r in sub.sort_values(["coin", "win", "i"]).itertuples():
            k = (r.coin, r.win)
            if k in last and r.i - last[k] < h:
                continue
            last[k] = r.i
            keep.append(r.Index)
        return sub.loc[keep]

    def summ(sub, h):
        s = sub.dropna(subset=[f"u{h}"])
        g = s.groupby("day")[f"u{h}"].sum()
        n = len(s)
        t = s[f"u{h}"].sum() / (np.sqrt((g ** 2).sum())) if n > 1 else np.nan
        return {"n": n, "days": s.day.nunique(), "mean_u": s[f"u{h}"].mean(), "mean_tot": s[f"f{h}"].mean(), "t_day": t, "hit": (s[f"f{h}"] > 0).mean()}

    tab = {}
    for h in (1, 2, 3, 5, 10):
        p = dedup(df[df.pierce], h)
        bk = dedup(df[df.brk], h)
        base = df[df.i % h == 0]
        tab[f"pierce h{h}"] = summ(p, h)
        tab[f"breakdown h{h}"] = summ(bk, h)
        tab[f"all FA h{h}"] = summ(base, h)
    out["by horizon"] = pd.DataFrame(tab).T
    p5 = dedup(df[df.pierce], 5).dropna(subset=["u5"]).copy()
    p5["loc_q"] = pd.qcut(p5["loc"], 3, labels=["closeHigh", "mid", "closeLow"])
    out["pierce 5d by close location tercile"] = p5.groupby("loc_q")[["u5", "u10", "u2", "loc"]].agg(["mean", "count"])
    p5["depth_q"] = pd.qcut(p5["depth"], 3, labels=["shallow", "mid", "deep"])
    out["pierce by depth tercile"] = p5.groupby("depth_q")[["u2", "u5", "u10", "depth"]].mean()
    p5["r20_q"] = pd.qcut(p5["r20"], 3, labels=["fell most", "mid", "fell least"])
    out["pierce by 20d return tercile"] = p5.groupby("r20_q")[["u2", "u5", "u10", "r20"]].mean()
    p5["ret1_q"] = pd.qcut(p5["ret1"], 3, labels=["down day", "mid", "up day"])
    out["pierce by day return tercile"] = p5.groupby("ret1_q")[["u2", "u5", "u10", "ret1"]].mean()
    out["pierce by coin"] = p5.groupby("coin")[["u5", "u10"]].agg(["mean", "count"])
    out["pierce by year"] = p5.groupby("year")[["u5", "u10"]].agg(["mean", "count"])
    out["spearman u5 vs loc, depth, r20, ret1, reclaim"] = pd.Series({k: stats.spearmanr(p5[k], p5["u5"], nan_policy="omit")[0] for k in ["loc", "depth", "r20", "ret1", "reclaim"]})
    out["spearman u10 vs loc, depth, r20, ret1, reclaim"] = pd.Series({k: stats.spearmanr(p5[k], p5["u10"], nan_policy="omit")[0] for k in ["loc", "depth", "r20", "ret1", "reclaim"]})
    return out
