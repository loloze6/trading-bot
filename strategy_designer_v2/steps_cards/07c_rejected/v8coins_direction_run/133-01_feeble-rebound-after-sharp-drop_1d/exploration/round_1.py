def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        r5 = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - 5, 5)
            r5 += list(c[idx + 5] / c[idx] - 1)
        drift[coin] = (np.mean(r5), np.std(r5, ddof=1))
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            z = r1 / sd
            n = len(b)
            for t in range(3, n):
                f = t - 2
                if not (z.iloc[f] <= -2):
                    continue
                pre = c.iloc[f - 1]
                low = c.iloc[f:t + 1].min()
                if pre - low <= 0:
                    continue
                share = (c.iloc[t] - low) / (pre - low)
                rec = {"coin": coin, "win": w, "t": t, "day": str(b["timestamp"].iloc[t])[:10],
                       "share": share, "z": z.iloc[f],
                       "reg": f"{b['regime_trend'].iloc[t]} {b['regime_agitation'].iloc[t]}",
                       "trend": b["regime_trend"].iloc[t], "year": str(b["timestamp"].iloc[t])[:4]}
                for h in (1, 2, 3, 5, 10):
                    rec[f"f{h}"] = c.iloc[t + h] / c.iloc[t] - 1 if t + h < n else np.nan
                rec["x5"] = rec["f5"] - drift[coin][0] if not np.isnan(rec["f5"]) else np.nan
                rec["s5"] = rec["x5"] / drift[coin][1] if not np.isnan(rec["x5"]) else np.nan
                rows.append(rec)
    E = pd.DataFrame(rows)
    # dedupe: keep events at least 5 bars apart per coin/window
    keep = []
    for (coin, w), g in E.groupby(["coin", "win"]):
        last = -99
        for i, r in g.sort_values("t").iterrows():
            if r["t"] - last >= 5:
                keep.append(i); last = r["t"]
    E = E.loc[keep].dropna(subset=["x5"])
    def summ(g):
        x = g["x5"]
        out = {"n": len(g), "days": g["day"].nunique(), "mean_x5%": 100 * x.mean(),
               "t_x5": stats.ttest_1samp(x, 0).statistic if len(g) > 2 else np.nan,
               "mean_f1%": 100 * g["f1"].mean(), "mean_f2%": 100 * g["f2"].mean(),
               "mean_f3%": 100 * g["f3"].mean(), "mean_f10%": 100 * g["f10"].mean(),
               "corr_share_x5": g["share"].corr(g["x5"]) if len(g) > 3 else np.nan,
               "share_med": g["share"].median()}
        return pd.Series(out)
    res = {}
    res["all_by_regime"] = E.groupby("reg").apply(summ)
    res["all_by_trend"] = E.groupby("trend").apply(summ)
    E["shareq"] = pd.cut(E["share"], [-0.01, 0.25, 0.5, 0.75, 1.0, 99], labels=["0-25", "25-50", "50-75", "75-100", ">100"])
    res["all_by_share"] = E.groupby("shareq").apply(summ)
    RA = E[E["reg"] == "rising agitated"]
    res["RA_by_share"] = RA.groupby("shareq").apply(summ)
    res["RA_by_coin"] = RA.groupby("coin").apply(summ)
    res["RA_by_year"] = RA.groupby("year").apply(summ)
    R = E[E["trend"] == "rising"]
    res["rising_by_share"] = R.groupby("shareq").apply(summ)
    E["zq"] = pd.qcut(E["z"], 3)
    res["all_by_fall_size"] = E.groupby("zq").apply(summ)
    res["all_by_coin"] = E.groupby("coin").apply(summ)
    res["slope_share_s5_all"] = str(stats.linregress(E["share"].clip(-1, 3), E["s5"])[:4])
    return res
