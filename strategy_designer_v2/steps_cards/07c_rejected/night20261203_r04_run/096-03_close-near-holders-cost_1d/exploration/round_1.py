def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    allrows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            raw = b.get("debug_info.components.vwap_near.last_history_value")
            for h in [1, 3, 5, 10, 20]:
                for i in range(0, n - h, h):
                    r = c[i + h] / c[i] - 1
                    rec = dict(coin=coin, win=w, h=h, i=i, ret=r,
                               trend=b.loc[i, "regime_trend"], ag=b.loc[i, "regime_agitation"],
                               raw=(raw.iloc[i] if raw is not None else np.nan),
                               fc=b.loc[i, "forecast"],
                               past5=(c[i] / c[i - 5] - 1) if i >= 5 else np.nan,
                               past20=(c[i] / c[i - 20] - 1) if i >= 20 else np.nan,
                               year=pd.Timestamp(b.loc[i, "timestamp"]).year)
                    allrows.append(rec)
    df = pd.DataFrame(allrows)
    # drift per coin per h over all windows
    drift = df.groupby(["coin", "h"])["ret"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["ret"] - df["drift"]
    df["short_ex"] = -df["ex"]
    df["short_tot"] = -df["ret"]
    fc = df[(df.trend == "falling") & (df.ag == "calm")].copy()
    fc["D"] = np.where(fc.raw > 0, 1 / fc.raw - 1, np.nan)
    out = {}
    def summ(g):
        x = g["short_ex"]
        return pd.Series(dict(n=len(x), mean_short_ex=x.mean(), t=x.mean() / (x.std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan, mean_short_tot=g["short_tot"].mean()))
    out["by_horizon_fallingcalm"] = fc.groupby("h").apply(summ)
    f5 = fc[fc.h == 5].copy()
    f5["Dq"] = pd.qcut(f5["D"], 5, duplicates="drop")
    out["h5_by_D_quintile"] = f5.groupby("Dq").apply(summ)
    for h in [10, 20]:
        fh = fc[fc.h == h].copy()
        fh["Dq"] = pd.qcut(fh["D"], 4, duplicates="drop")
        out[f"h{h}_by_D_quartile"] = fh.groupby("Dq").apply(summ)
    out["h5_by_coin"] = f5.groupby("coin").apply(summ)
    out["h5_by_year"] = f5.groupby("year").apply(summ)
    f5["p5q"] = pd.qcut(f5["past5"], 4, duplicates="drop")
    out["h5_by_past5_quartile"] = f5.groupby("p5q").apply(summ)
    f5["p20q"] = pd.qcut(f5["past20"], 4, duplicates="drop")
    out["h5_by_past20_quartile"] = f5.groupby("p20q").apply(summ)
    # correlation D vs short_ex at each horizon
    cor = {}
    for h, g in fc.groupby("h"):
        g = g.dropna(subset=["D"])
        if len(g) > 10:
            r, p = stats.spearmanr(g["D"], g["short_ex"])
            cor[h] = (len(g), r, p)
    out["spearman_D_vs_shortex"] = pd.DataFrame(cor, index=["n", "rho", "p"]).T
    # other regimes for context at h=5
    out["h5_all_regimes"] = df[df.h == 5].groupby(["trend", "ag"]).apply(summ)
    return out
