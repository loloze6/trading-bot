def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = pd.Series(b["close"].values)
            r1 = c.pct_change()
            sd30 = r1.rolling(30).std()
            ret30 = c / c.shift(30) - 1
            ret7p = c / c.shift(7) - 1
            ratio = ret30 / (sd30 * np.sqrt(30))
            for off in range(7):
                for i in range(off, len(b), 7):
                    d = {"coin": coin, "w": w, "off": off, "fc": b["forecast"].iloc[i],
                         "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                         "ratio": ratio.iloc[i], "ret30": ret30.iloc[i], "ret7p": ret7p.iloc[i],
                         "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date())}
                    for h in (7, 14):
                        d[f"f{h}"] = c.iloc[i + h] / c.iloc[i] - 1 if i + h < len(c) else np.nan
                    rows.append(d)
    df = pd.DataFrame(rows)
    g0 = df[df["off"] == 0]
    for h in (7, 14):
        m = g0.groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = -(df[f"f{h}"] - df["coin"].map(m))
    cc = (df["trend"] == "choppy") & (df["agit"] == "calm") & (df["ret30"] < 0)
    s = df[cc].dropna(subset=["x7", "ratio"]).copy()

    def tday(sub, col):
        g = sub.dropna(subset=[col]).groupby("day")[col].sum()
        return g.mean() / (g.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan

    out = {}
    res = []
    for off in range(7):
        q = s[s["off"] == off]
        med = q["ratio"].median()
        big = q[q["ratio"] <= med]; small = q[q["ratio"] > med]
        res.append({"off": off, "n": len(q), "mean_x7": q["x7"].mean(), "t7": tday(q, "x7"),
                    "big_minus_small_x7": big["x7"].mean() - small["x7"].mean(),
                    "mean_x14": q["x14"].mean(),
                    "big_minus_small_x14": big["x14"].mean() - small["x14"].mean(),
                    "sp_ratio_x7": stats.spearmanr(-q["ratio"], q["x7"]).correlation,
                    "sp_ret30_x7": stats.spearmanr(-q["ret30"], q["x7"]).correlation,
                    "sp_ret7p_x7": stats.spearmanr(-q["ret7p"], q["x7"], nan_policy="omit").correlation})
    out["by_offset"] = pd.DataFrame(res).set_index("off")
    s["rq"] = pd.qcut(s["ratio"].rank(method="first"), 4, labels=["r1mostneg", "r2", "r3", "r4leastneg"])
    out["pooled_offsets_by_ratio_q"] = s.groupby("rq").agg(n=("x7", "size"), x7=("x7", "mean"),
                                                           x14=("x14", "mean"), ret30=("ret30", "mean"))
    s["pq"] = pd.qcut(s["ret7p"].rank(method="first"), 4, labels=["p1mostneg", "p2", "p3", "p4"])
    out["pooled_by_past7_q"] = s.groupby("pq").agg(n=("x7", "size"), x7=("x7", "mean"), ret7p=("ret7p", "mean"))
    out["pooled_by_coin"] = s.groupby("coin").agg(n=("x7", "size"), x7=("x7", "mean"), x14=("x14", "mean"))
    return out
