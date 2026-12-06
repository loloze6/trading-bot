def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []; drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            f3 = c.shift(-3) / c - 1
            allr.append(f3.iloc[::3])
            fc = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            g = (fc != fc.shift()).cumsum()
            age = fc.groupby(g).cumcount()
            first_run_at_start = (g == g.iloc[0])
            # days since highest close of past 60 days
            idx = np.arange(len(c))
            dsh = pd.Series(idx).rolling(60, min_periods=20).apply(lambda x: 0, raw=True)
            arr = c.values; ds = np.full(len(c), np.nan)
            for i in range(len(c)):
                lo = max(0, i - 59)
                if i - lo >= 19:
                    ds[i] = i - (lo + int(np.argmax(arr[lo:i+1])))
            fall_trend = (b["regime_trend"] == "falling")
            gt = (fall_trend != fall_trend.shift()).cumsum()
            age_fall = fall_trend.groupby(gt).cumcount()
            df = pd.DataFrame({"coin": coin, "win": w, "f3": f3, "fc": fc, "age": age,
                               "censored": first_run_at_start, "ds": ds, "age_fall": age_fall,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "off": idx % 3, "pos": b["postRebalance_current_allocation"],
                               "r1n": c.shift(-1) / c - 1})
            rows.append(df)
        drift[coin] = pd.concat(allr).mean()
    d = pd.concat(rows, ignore_index=True)
    d["drift"] = d.coin.map(drift); d["u"] = d.f3 - d.drift
    out = {}
    def summ(s, col):
        s = s.dropna(subset=[col, "u"])
        r, p = stats.spearmanr(s[col], s.u)
        # day-clustered regression slope t
        s = s.assign(x=(s[col] - s[col].mean()) / s[col].std())
        beta = (s.x * s.u).sum() / (s.x ** 2).sum()
        e = s.x * (s.u - s.u.mean() - beta * s.x)
        se = np.sqrt((e.groupby(s.day).sum() ** 2).sum()) / (s.x ** 2).sum()
        return pd.Series({"n": len(s), "days": s.day.nunique(), "spearman": r, "beta_per_sd": beta, "t_clustered": beta / se})
    res = {}
    for off in [0, 1, 2]:
        s = d[d.fc & (d.off == off) & d.f3.notna()]
        res[f"age_off{off}"] = summ(s, "age")
        res[f"agefall_off{off}"] = summ(s, "age_fall")
        res[f"ds_off{off}"] = summ(s, "ds")
    s0 = d[d.fc & (d.off == 0) & d.f3.notna()]
    res["age_uncensored_off0"] = summ(s0[~s0.censored], "age")
    out["slopes"] = pd.DataFrame(res).T.round(4)
    s0 = s0.copy()
    s0["ab"] = pd.cut(s0.age, [-1, 20, 40, 60, 80, 400])
    out["age_bins"] = s0.groupby("ab").u.agg(["size", "mean", "std"]).assign(t=lambda x: x["mean"] / (x["std"] / np.sqrt(x["size"]))).round(4)
    s0["late"] = s0.age >= s0.age.median()
    out["late_by_win"] = s0.groupby(["win", "late"]).u.agg(["size", "mean"]).unstack().round(4)
    out["late_by_coin"] = s0.groupby(["coin", "late"]).u.agg(["size", "mean"]).unstack().round(4)
    out["late_by_year"] = s0.groupby(["year", "late"]).u.agg(["size", "mean"]).unstack().round(4)
    s0["db"] = pd.qcut(s0.ds, 4, duplicates="drop")
    out["ds_bins"] = s0.groupby("db").u.agg(["size", "mean"]).round(4)
    # book: next-day return of the held position by age, all fc bars
    a = d[d.fc & d.r1n.notna()].copy()
    a["g"] = a.pos * a.r1n
    a["ab"] = pd.cut(a.age, [-1, 20, 40, 60, 80, 400])
    out["book_by_age"] = a.groupby("ab").agg(n=("g", "size"), pos=("pos", "mean"), gain_bps=("g", lambda x: x.mean() * 1e4), coin_bps=("r1n", lambda x: x.mean() * 1e4)).round(3)
    out["age_vs_depth_corr"] = float(np.nan)
    return out
