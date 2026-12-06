def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            rets += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(rets) if rets else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            fcm = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            grp = (fcm != fcm.shift()).cumsum()
            f = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "fwd": c.shift(-H) / c - 1,
                "fwd1": c.shift(-1) / c - 1,
                "ret3": (c / c.shift(3) - 1) / (sd30 * np.sqrt(3)),
                "ret14": (c / c.shift(14) - 1) / (sd30 * np.sqrt(14)),
                "age": fcm.groupby(grp).cumcount() + 1,
                "fcm": fcm,
                "ts": pd.to_datetime(b["timestamp"]),
                "alloc": b["postRebalance_current_allocation"],
                "dist200": c / c.rolling(200, min_periods=150).mean() - 1,
            })
            # age counted in trend falling only (independent of calm)
            fl = b["regime_trend"] == "falling"
            g2 = (fl != fl.shift()).cumsum()
            f["fage"] = fl.groupby(g2).cumcount() + 1
            rows.append(f)
    d = pd.concat(rows, ignore_index=True)
    d["drift"] = d["coin"].map(drift)
    d["ex"] = d["fwd"] - d["drift"]
    g = d[(d.pos % H == 0) & d.fcm & d.fwd.notna()].copy()
    out = {}
    def dayt(s, col):
        # t with same-day cases summed
        x = s.groupby(s.ts.dt.normalize())[col].sum()
        return len(x), x.mean() / (x.std() / np.sqrt(len(x)))
    for k in ["age", "fage", "ret3", "dist200"]:
        s = g[[k, "ex", "win", "coin", "ts"]].replace([np.inf, -np.inf], np.nan).dropna()
        sl = stats.linregress(s[k].rank(pct=True), s["ex"])
        out[k + " ols on rank: slope, t, n"] = f"{sl.slope:.4f}, {sl.slope/sl.stderr:.2f}, {len(s)}"
        s["half"] = np.where(s[k] >= s[k].median(), "high", "low")
        tab = s.groupby(["win", "half"])["ex"].mean().unstack().round(4)
        tab["n"] = s.groupby("win").size()
        out[k + " by window, ex mean low/high half"] = tab
        out[k + " by coin"] = s.groupby(["coin", "half"])["ex"].mean().unstack().round(4)
        hi = s[s.half == "high"].copy(); lo = s[s.half == "low"].copy()
        out[k + " high half: days, day-t"] = str(dayt(hi, "ex"))
        out[k + " low half: days, day-t"] = str(dayt(lo, "ex"))
    out["age deciles ex%"] = (g.groupby(pd.qcut(g.age.rank(method='first'), 5, labels=False))
                              .agg(age_min=("age", "min"), age_max=("age", "max"), n=("ex", "size"),
                                   ex=("ex", "mean"))).round(4)
    out["corr age vs ret14"] = g[["age", "ret14", "dist200"]].corr(method="spearman").round(3)
    # daily-level: fwd1 in fcm by age bucket
    dd = d[d.fcm & d.fwd1.notna()]
    out["daily next-day ret by age bucket (bps)"] = (dd.groupby(pd.cut(dd.age, [0, 20, 40, 60, 80, 200]))["fwd1"]
                                                     .agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4).round(2))
    return out
