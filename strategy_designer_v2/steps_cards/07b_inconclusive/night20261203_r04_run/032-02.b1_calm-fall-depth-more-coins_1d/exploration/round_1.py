def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [1, 3, 5, 10]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            hi30 = pd.Series(c).rolling(30, min_periods=30).max().values
            depth = c / hi30 - 1
            ret5 = np.full(n, np.nan); ret5[5:] = c[5:] / c[:-5] - 1
            for i in range(0, n, 3):
                r = {"coin": coin, "win": w, "i": i,
                     "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                     "depth": depth[i], "past5": ret5[i],
                     "year": pd.Timestamp(b["timestamp"].iloc[i]).year}
                for h in H:
                    r[f"f{h}"] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(r)
    df = pd.DataFrame(rows)
    # drift per coin, 3-bar
    drift = df.groupby("coin")["f3"].mean()
    df["u3"] = df["f3"] - df["coin"].map(drift)
    reg = df[(df.trend == "falling") & (df.agit == "calm") & df.depth.notna()].copy()
    reg["q"] = pd.qcut(reg["depth"], 3, labels=["deep", "mid", "shallow"])
    out = {}
    out["n_regime_cases_by_coin"] = reg.groupby("coin").size()
    def dd(g, col="f3"):
        a = g[g.q == "deep"][col].dropna(); s = g[g.q == "shallow"][col].dropna()
        if len(a) < 5 or len(s) < 5: return pd.Series({"diff": np.nan, "t": np.nan, "nd": len(a), "ns": len(s)})
        t = stats.ttest_ind(a, s, equal_var=False).statistic
        return pd.Series({"diff": a.mean() - s.mean(), "t": t, "nd": len(a), "ns": len(s)})
    out["by_horizon"] = pd.DataFrame({f"f{h}": dd(reg, f"f{h}") for h in H}).T
    out["by_coin_f3"] = reg.groupby("coin").apply(dd)
    out["by_year_f3"] = reg.groupby("year").apply(dd)
    reg["q5"] = pd.qcut(reg["depth"], 5, labels=False)
    out["quintile_means"] = reg.groupby("q5").agg(depth=("depth", "mean"), f1=("f1", "mean"), f3=("f3", "mean"), u3=("u3", "mean"), f5=("f5", "mean"), f10=("f10", "mean"), n=("f3", "count"))
    # per-coin tercile (within coin)
    reg["qc"] = reg.groupby("coin")["depth"].transform(lambda x: pd.qcut(x, 3, labels=False, duplicates="drop"))
    a = reg[reg.qc == 0]["f3"].dropna(); s = reg[reg.qc == 2]["f3"].dropna()
    out["within_coin_terciles_f3"] = pd.Series({"diff": a.mean() - s.mean(), "t": stats.ttest_ind(a, s, equal_var=False).statistic, "n": len(a)})
    # recent 5-day fall split
    reg["p5neg"] = np.where(reg.past5 < 0, "past5_down", "past5_up")
    out["by_past5_f3"] = reg.groupby("p5neg").apply(dd)
    # outside regime: same depth relation in other regimes
    oth = df[df.depth.notna()].copy()
    oth["reg"] = oth.trend + "_" + oth.agit
    oth["q"] = oth.groupby("reg")["depth"].transform(lambda x: pd.qcut(x, 3, labels=["deep", "mid", "shallow"], duplicates="drop") if x.nunique() > 3 else "mid")
    out["other_regimes_f3"] = oth.groupby("reg").apply(dd)
    # rank correlation depth vs f3 in regime
    m = reg[["depth", "f3"]].dropna()
    out["spearman_depth_f3"] = float(stats.spearmanr(m.depth, m.f3).correlation)
    return out
