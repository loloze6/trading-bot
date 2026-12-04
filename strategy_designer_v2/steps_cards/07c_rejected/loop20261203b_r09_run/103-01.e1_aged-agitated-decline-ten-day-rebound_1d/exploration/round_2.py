def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [5, 10]
    rows = []
    for coin, wins in data["bars"].items():
        means = {}
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            means[h] = np.mean(rs)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            age = np.zeros(len(b)); run = 0
            for i in range(len(b)):
                run = run + 1 if fa[i] else 0
                age[i] = run
            hi60 = pd.Series(c).rolling(60, min_periods=1).max().values
            dd = c / hi60 - 1
            dlow = np.array([i - (max(0, i - 19) + int(np.argmin(c[max(0, i - 19):i + 1]))) for i in range(len(c))])
            alloc = b["postRebalance_current_allocation"].values
            for i in range(len(b)):
                if not fa[i]:
                    continue
                r = {"coin": coin, "w": w, "pos": i, "age": age[i], "dd": dd[i], "dlow": dlow[i],
                     "year": pd.Timestamp(b["timestamp"].iloc[i]).year, "alloc": alloc[i],
                     "r1": (c[i + 1] / c[i] - 1) if i + 1 < len(c) else np.nan}
                for h in H:
                    r[f"x{h}"] = c[i + h] / c[i] - 1 - means[h] if i + h < len(c) else np.nan
                    r[f"g{h}"] = (i % h == 0)
                rows.append(r)
    df = pd.DataFrame(rows)
    bins = [0, 10, 20, 30, 45, 100]
    df["ab"] = pd.cut(df["age"], bins)
    for h in H:
        g = df[df[f"g{h}"] & df[f"x{h}"].notna()]
        t = g.groupby("ab", observed=True)[f"x{h}"].agg(["count", "mean", "std"])
        t["mean"] *= 100; t["t"] = t["mean"] / 100 / (t["std"] / np.sqrt(t["count"]))
        out[f"grid_agebin_h{h}"] = t
        # all-bars info (overlapping)
        a = df[df[f"x{h}"].notna()]
        out[f"allbars_agebin_h{h}_info"] = a.groupby("ab", observed=True)[f"x{h}"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"] * 100)
        # young (<=15) vs older, by coin and year
        g = g.assign(old=g["age"] > 15)
        out[f"young_vs_old_coin_h{h}"] = g.groupby(["coin", "old"])[f"x{h}"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"] * 100)
        out[f"young_vs_old_year_h{h}"] = g.groupby(["year", "old"])[f"x{h}"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"] * 100)
        yo = g[g["old"]][f"x{h}"]; yy = g[~g["old"]][f"x{h}"]
        out[f"old_minus_young15_h{h}"] = pd.Series({"diff%": 100 * (yo.mean() - yy.mean()),
                                                    "welch_t": stats.ttest_ind(yo, yy, equal_var=False)[0],
                                                    "n_old": len(yo), "n_young": len(yy)})
        # partial: regress x on age, dd, dlow
        s = g[["age", "dd", "dlow", f"x{h}"]].dropna()
        X = np.column_stack([np.ones(len(s)), s["age"], s["dd"], s["dlow"]])
        beta, res, *_ = np.linalg.lstsq(X, s[f"x{h}"].values, rcond=None)
        e = s[f"x{h}"].values - X @ beta
        sig2 = e @ e / (len(s) - 4)
        se = np.sqrt(np.diag(sig2 * np.linalg.inv(X.T @ X)))
        out[f"ols_h{h}"] = pd.DataFrame({"beta": beta, "t": beta / se}, index=["const", "age", "dd60", "dlow"])
    df["gain"] = df["alloc"] * df["r1"]
    out["book_gain_by_age_bps"] = df.groupby("ab", observed=True).agg(n=("gain", "size"), gain_bps=("gain", lambda x: 1e4 * x.mean()),
                                                                       alloc=("alloc", "mean"), coin_r1_bps=("r1", lambda x: 1e4 * x.mean()))
    return out
