def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    # per coin baseline 20-bar mean return on non-overlapping grid of all windows
    hs = [5, 10, 20, 40]
    rows = []
    base = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in hs}
        for w, df in wins.items():
            c = df["close"].values
            for h in hs:
                for i in range(0, len(c) - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        base[coin] = {h: np.mean(allr[h]) for h in hs}
        for w, df in wins.items():
            c = df["close"].values
            n = len(c)
            # rolling prior-365 max is not available across window start; use within-window expanding info where possible
            # use forecast>0 as clearing-in-regime signal (recorded), and peak age column
            col = "debug_info.components"
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            f = df["forecast"].fillna(0).values
            # clearing bars inside regime: forecast>0 or regime slot trending
            clr = (df["regime"] == "trending").values
            for i in range(n):
                if not rc.iloc[i]:
                    continue
                r = {"coin": coin, "win": w, "pos": i, "clear": bool(clr[i]), "fc": f[i],
                     "year": pd.Timestamp(df["timestamp"].iloc[i]).year}
                for h in hs:
                    r[f"x{h}"] = (c[i + h] / c[i] - 1 - base[coin][h]) if i + h < n else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    out["rc days by clear"] = d.groupby("clear")[[f"x{h}" for h in hs]].agg(["mean", "count"])
    # grid-thinned clear cases at each horizon
    res = []
    for h in hs:
        sub = d[d.clear].copy()
        sub["cell"] = sub["pos"] // h
        s = sub.dropna(subset=[f"x{h}"]).groupby(["coin", "win", "cell"]).first()
        oth = d[~d.clear].copy(); oth["cell"] = oth["pos"] // h
        o = oth.dropna(subset=[f"x{h}"]).groupby(["coin", "win", "cell"]).first()
        x = s[f"x{h}"]
        t = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
        tw = stats.ttest_ind(x, o[f"x{h}"], equal_var=False).statistic
        res.append({"h": h, "n": len(x), "mean": x.mean(), "median": x.median(), "t": t,
                    "share>0": (x > 0).mean(), "other_mean": o[f"x{h}"].mean(), "t_vs_other": tw})
    out["clear cases by horizon"] = pd.DataFrame(res)
    s = d[d.clear].copy(); s["cell"] = s["pos"] // 20
    s = s.dropna(subset=["x20"]).groupby(["coin", "win", "cell"]).first().reset_index()
    out["by coin x20"] = s.groupby("coin")["x20"].agg(["mean", "median", "count"])
    out["by year x20"] = s.groupby("year")["x20"].agg(["mean", "median", "count"])
    s["fcq"] = pd.qcut(s["fc"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["by forecast tercile x20"] = s.groupby("fcq")[["x20", "x10", "x40", "fc"]].mean()
    out["n clear bars all"] = int(d.clear.sum())
    out["share of clears positive fc"] = float((d[d.clear].fc > 0).mean())
    return out
