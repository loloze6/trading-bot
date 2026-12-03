def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [1, 3, 5, 10]
    L = [5, 10, 20, 30, 60]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            hi30 = pd.Series(c).rolling(30, min_periods=30).max().values
            depth = c / hi30 - 1
            dz = b["debug_info.components.depth.last_history_value"].values
            pos = b["postRebalance_current_allocation"].values
            past = {}
            for l in L:
                a = np.full(n, np.nan); a[l:] = c[l:] / c[:-l] - 1; past[l] = a
            for i in range(0, n, 3):
                r = {"coin": coin, "win": w, "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                     "depth": depth[i], "dz": dz[i], "pos": pos[i],
                     "year": pd.Timestamp(b["timestamp"].iloc[i]).year}
                for l in L: r[f"p{l}"] = past[l][i]
                for h in H: r[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(r)
    df = pd.DataFrame(rows)
    for h in H:
        df[f"u{h}"] = df[f"f{h}"] - df.groupby("coin")[f"f{h}"].transform("mean")
    reg = df[(df.trend == "falling") & (df.agit == "calm")].copy()
    out = {}
    def tdiff(x, col, by):
        m = x[[by, col]].dropna()
        if len(m) < 30: return pd.Series({"diff": np.nan, "t": np.nan, "n3": np.nan, "spear": np.nan})
        q1, q2 = m[by].quantile([1/3, 2/3])
        a = m[m[by] <= q1][col]; s = m[m[by] >= q2][col]
        return pd.Series({"diff": a.mean() - s.mean(), "t": stats.ttest_ind(a, s, equal_var=False).statistic,
                          "n3": len(a), "spear": stats.spearmanr(m[by], m[col]).correlation})
    tab = {}
    for by in ["depth", "dz"] + [f"p{l}" for l in L]:
        for col in ["u3", "u10"]:
            tab[f"{by}|{col}"] = tdiff(reg, col, by)
    out["signal_vs_unusual_move"] = pd.DataFrame(tab).T
    # within-coin standardised depth (z of depth vs coin's own regime cases)
    reg["dzc"] = reg.groupby("coin")["depth"].transform(lambda x: (x - x.mean()) / x.std())
    out["within_coin_z_depth"] = pd.DataFrame({c: tdiff(reg, c, "dzc") for c in ["u1", "u3", "u5", "u10"]}).T
    # per-coin mean unusual 3-day move and mean depth (between-coin composition)
    out["per_coin"] = reg.groupby("coin").agg(depth=("depth", "mean"), u3=("u3", "mean"), u10=("u10", "mean"), n=("u3", "count"))
    # overall mean unusual move in regime (is falling calm itself followed by falls?)
    m = reg["u3"].dropna()
    out["regime_mean_u3"] = pd.Series({"mean": m.mean(), "t": m.mean() / (m.std() / np.sqrt(len(m))), "n": len(m)})
    m = reg["f3"].dropna()
    out["regime_mean_f3"] = pd.Series({"mean": m.mean(), "t": m.mean() / (m.std() / np.sqrt(len(m))), "n": len(m)})
    # depth quintiles of 20-day return
    reg["q5"] = pd.qcut(reg["p20"], 5, labels=False)
    out["p20_quintiles"] = reg.groupby("q5").agg(p20=("p20", "mean"), u3=("u3", "mean"), u10=("u10", "mean"), n=("u3", "count"))
    return out
