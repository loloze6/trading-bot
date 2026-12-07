def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [3, 5, 10]
    rows = []
    for coin, ws in data["bars"].items():
        dr = {}
        sd = {}
        for h in H:
            v = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                v.append(c[idx + h] / c[idx] - 1)
            a = np.concatenate(v)
            dr[h] = a.mean(); sd[h] = a.std()
        for w, b in ws.items():
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values
            n = len(c)
            ret = pd.Series(c).pct_change()
            sd20 = ret.rolling(20).std().values
            ts = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            rt = b["regime_trend"].values; ra = b["regime_agitation"].values
            for i in range(0, n, 5):
                if not (rt[i] == "rising" and ra[i] == "agitated"): continue
                if i < 20: continue
                r = {"coin": coin, "window": w, "day": ts[i], "year": pd.Timestamp(ts[i]).year,
                     "f": b["forecast"].values[i],
                     "width": ((hi[i] - lo[i]) / c[i]) / sd20[i] if sd20[i] > 0 else np.nan,
                     "r5s": (c[i] / c[i - 5] - 1) / (sd20[i] * np.sqrt(5)) if sd20[i] > 0 else np.nan,
                     "r1s": (c[i] / c[i - 1] - 1) / sd20[i] if sd20[i] > 0 else np.nan,
                     "r20s": (c[i] / c[i - 20] - 1) / (sd20[i] * np.sqrt(20)) if sd20[i] > 0 else np.nan}
                for h in H:
                    r[f"x{h}"] = (c[i + h] / c[i] - 1 - dr[h]) if i + h < n else np.nan
                    r[f"s{h}"] = r[f"x{h}"] / sd[h] if i + h < n else np.nan
                rows.append(r)
    C = pd.DataFrame(rows)
    out["n regime grid cases"] = len(C)
    out["n days"] = C["day"].nunique()
    def clus_t(df, x, y):
        s = df[[x, y, "day"]].dropna()
        X = s[x] - s[x].mean(); Y = s[y]
        b = (X * (Y - Y.mean())).sum() / (X ** 2).sum()
        e = Y - Y.mean() - b * X
        g = (X * e).groupby(s["day"]).sum()
        se = np.sqrt((g ** 2).sum()) / (X ** 2).sum()
        return b, b / se, len(s)
    res = {}
    for feat in ["width", "r5s", "r1s", "r20s"]:
        for h in H:
            b, t, nn = clus_t(C, feat, f"x{h}")
            res[f"{feat}_h{h}"] = {"slope": b, "t_day": t, "n": nn}
    out["slopes in regime (clustered by day)"] = pd.DataFrame(res).T.round(4)
    for feat in ["r5s", "width", "r1s"]:
        C["q"] = pd.qcut(C[feat], 4, labels=False, duplicates="drop")
        out[f"quartiles of {feat}"] = C.groupby("q").agg(n=("x5", "count"), v=(feat, "mean"), x3=("x3", "mean"), x5=("x5", "mean"), x10=("x10", "mean"), s5=("s5", "mean")).round(4)
    C["q"] = pd.qcut(C["r5s"], 2, labels=False)
    out["r5s top half minus bottom half x5 by year"] = C.groupby("year").apply(lambda g: pd.Series({"n": len(g), "diff_x5": g[g.q == 1]["x5"].mean() - g[g.q == 0]["x5"].mean()})).round(4)
    out["r5s top half minus bottom half x5 by coin"] = C.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "diff_x5": g[g.q == 1]["x5"].mean() - g[g.q == 0]["x5"].mean()})).round(4)
    top = C[C.q == 1]["x5"].dropna(); bot = C[C.q == 0]["x5"].dropna()
    out["welch t top-bottom x5"] = float(stats.ttest_ind(top, bot, equal_var=False).statistic)
    out["top half mean x5 and t"] = f"{top.mean():.4f} t {top.mean()/top.std()*np.sqrt(len(top)):.2f} n {len(top)}"
    return out
