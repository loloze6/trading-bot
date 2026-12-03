def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        drift = {}
        for h in (3, 7, 14):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[h] = (np.mean(rs) if rs else 0.0, np.std(rs, ddof=1) if len(rs) > 1 else np.nan)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            prior_low = c.shift(1).rolling(30, min_periods=30).min()
            depth = c / prior_low - 1
            ts = pd.to_datetime(b["timestamp"])
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            fc = b["forecast"].fillna(0)
            ret30 = c / c.shift(30) - 1
            for i in range(len(b)):
                if not reg.iloc[i] or np.isnan(depth.iloc[i]):
                    continue
                r = {"coin": coin, "win": w, "year": ts.iloc[i].year, "i": i,
                     "depth": depth.iloc[i], "fc": fc.iloc[i], "ret30": ret30.iloc[i],
                     "day": ts.iloc[i].normalize()}
                for h in (3, 7, 14):
                    if i + h < len(b):
                        r[f"x{h}"] = (c.iloc[i + h] / c.iloc[i] - 1) - drift[h][0]
                        r[f"g{h}"] = (i % h == 0)
                    else:
                        r[f"x{h}"] = np.nan
                        r[f"g{h}"] = False
                rows.append(r)
    df = pd.DataFrame(rows)
    df["brk"] = df["depth"] < 0
    out["n regime rows"] = len(df)

    def summ(d, col):
        d = d.dropna(subset=[col])
        if len(d) < 3:
            return pd.Series({"n": len(d), "days": np.nan, "mean": np.nan, "median": np.nan, "share_pos": np.nan, "t_day": np.nan})
        m = d[col].mean()
        g = d.groupby("day")[col].apply(lambda s: (s - m).sum())
        k = len(g)
        se = np.sqrt((g ** 2).sum()) / len(d) * np.sqrt(k / max(k - 1, 1))
        return pd.Series({"n": len(d), "days": k, "mean": m, "median": d[col].median(),
                          "share_pos": (d[col] > 0).mean(), "t_day": m / se if se > 0 else np.nan})

    res = {}
    for h in (3, 7, 14):
        g = df[df[f"g{h}"]]
        res[f"h{h} break"] = summ(g[g.brk], f"x{h}")
        res[f"h{h} nobreak"] = summ(g[~g.brk], f"x{h}")
        # first break day of a run (fresh low after a non-break day)
    out["by horizon (grid, regime)"] = pd.DataFrame(res).T

    try:
        g7 = df[df["g7"] & df["brk"]].dropna(subset=["x7"]).copy()
        g7["dq"] = pd.qcut(g7["depth"].rank(method="first"), 3, labels=["deep", "mid", "shallow"])
        out["h7 break by depth tercile"] = g7.groupby("dq", observed=True).agg(
            x7_mean=("x7", "mean"), x7_med=("x7", "median"), depth=("depth", "mean"), n=("x7", "count"))
        out["h7 break by coin"] = g7.groupby("coin")["x7"].agg(["mean", "median", "count"])
        out["h7 break by year"] = g7.groupby("year")["x7"].agg(["mean", "median", "count"])
        g7["r30q"] = pd.qcut(g7["ret30"].rank(method="first"), 2, labels=["fell more 30d", "fell less 30d"])
        out["h7 break by 30d return half"] = g7.groupby("r30q", observed=True).agg(
            x7_mean=("x7", "mean"), x7_med=("x7", "median"), r30=("ret30", "mean"), n=("x7", "count"))
    except Exception as e:
        out["err7"] = str(e)[:200]
    try:
        g14 = df[df["g14"] & df["brk"]].dropna(subset=["x14"])
        out["h14 break by coin"] = g14.groupby("coin")["x14"].agg(["mean", "median", "count"])
        g3 = df[df["g3"] & df["brk"]].dropna(subset=["x3"]).copy()
        g3["dq"] = pd.qcut(g3["depth"].rank(method="first"), 3, labels=["deep", "mid", "shallow"])
        out["h3 break by depth tercile"] = g3.groupby("dq", observed=True).agg(
            x3_mean=("x3", "mean"), depth=("depth", "mean"), n=("x3", "count"))
    except Exception as e:
        out["err14"] = str(e)[:200]
    b = df[df.brk].dropna(subset=["x7"])
    if len(b) > 5:
        out["all break bars depth vs x7 spearman"] = float(stats.spearmanr(b["depth"], b["x7"]).correlation)
    out["n all break bars"] = len(b)
    return out
