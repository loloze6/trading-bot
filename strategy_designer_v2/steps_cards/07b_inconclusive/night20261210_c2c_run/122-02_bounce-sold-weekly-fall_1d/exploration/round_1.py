def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    allret = {}  # coin -> list of all-window grid returns per horizon
    H = [1, 3, 7, 14]
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            n = len(c)
            for h in H:
                for i in range(0, n - h, h):
                    allret.setdefault((coin, h), []).append(c[i + h] / c[i] - 1)
            r3 = pd.Series(c).pct_change(3).values
            r1 = pd.Series(c).pct_change(1).values
            for i in range(0, n, 7):
                if i + 7 >= n:
                    break
                if b.loc[i, "regime_trend"] != "falling" or b.loc[i, "regime_agitation"] != "agitated":
                    continue
                d = {"coin": coin, "win": w, "year": pd.Timestamp(b.loc[i, "timestamp"]).year,
                     "r3": r3[i], "r1": r1[i], "fc": b.loc[i, "forecast"]}
                for h in H:
                    d["f%d" % h] = c[i + h] / c[i] - 1 if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    for h in H:
        drift = {k[0]: np.mean(v) for k, v in allret.items() if k[1] == h}
        df["x%d" % h] = df["f%d" % h] - df["coin"].map(drift)
    out = {}
    # all regime grid cases: excess per horizon (the brief's core claim)
    s = []
    for h in H:
        x = df["x%d" % h].dropna(); f = df["f%d" % h].dropna()
        s.append({"h": h, "n": len(x), "mean_total": f.mean(), "mean_excess": x.mean(),
                  "t_excess": stats.ttest_1samp(x, 0).statistic, "share_down": (f < 0).mean()})
    out["all_regime_by_h"] = pd.DataFrame(s)
    # by r3 quintile
    df["q"] = pd.qcut(df["r3"], 5, labels=False)
    out["by_r3_quint"] = df.groupby("q")[["r3", "f1", "x1", "x3", "x7", "x14"]].agg(["mean"]).round(4).assign(n=df.groupby("q").size())
    # slope of x_h on r3 for positive r3
    pos = df[df.r3 > 0]
    sl = []
    for h in H:
        d = pos[["r3", "x%d" % h]].dropna()
        lr = stats.linregress(d["r3"], d["x%d" % h])
        d2 = df[["r3", "x%d" % h]].dropna()
        lr2 = stats.linregress(d2["r3"], d2["x%d" % h])
        sl.append({"h": h, "n_pos": len(d), "slope_pos": lr.slope, "t_pos": lr.slope / lr.stderr,
                   "n_all": len(d2), "slope_all": lr2.slope, "t_all": lr2.slope / lr2.stderr})
    out["slopes"] = pd.DataFrame(sl)
    out["by_coin"] = df.groupby("coin").agg(n=("x7", "size"), x7=("x7", "mean"), x14=("x14", "mean"), r3pos=("r3", lambda v: (v > 0).mean()))
    out["by_year"] = df.groupby("year").agg(n=("x7", "size"), x1=("x1", "mean"), x7=("x7", "mean"), x14=("x14", "mean"))
    # r3 up vs down
    df["up"] = df.r3 > 0
    out["up_vs_down"] = df.groupby("up")[["x1", "x3", "x7", "x14"]].mean().assign(n=df.groupby("up").size())
    # f7 minus f1 (brief's falsifier)
    d = (df["f7"] - df["f1"]).dropna()
    out["f7_minus_f1"] = pd.Series({"mean": d.mean(), "t": stats.ttest_1samp(d, 0).statistic, "n": len(d)})
    return out
