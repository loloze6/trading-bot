def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            v = b["volume"].astype(float); c = b["close"].astype(float)
            base = v.shift(7).rolling(30).mean()
            base3 = v.shift(3).rolling(30).mean()
            r7 = v.rolling(7).mean() / base
            r3 = v.rolling(3).mean() / base3
            r1 = v / v.shift(1).rolling(30).mean()
            ret3 = c / c.shift(3) - 1
            for i in range(len(b)):
                d = {"coin": coin, "w": w, "i": i, "day": str(b["timestamp"].iloc[i])[:10],
                     "yr": str(b["timestamp"].iloc[i])[:4],
                     "r7": r7.iloc[i], "r3": r3.iloc[i], "r1": r1.iloc[i], "ret3": ret3.iloc[i],
                     "rc": (b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "calm")}
                for h in (1, 2, 3):
                    d[f"f{h}"] = c.iloc[i+h] / c.iloc[i] - 1 if i + h < len(b) else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    def clt(x, col="ex"):
        s = x.groupby("day")[col].sum()
        n = len(x)
        if len(s) < 3: return np.nan
        return x[col].mean() / (s.std(ddof=1) * np.sqrt(len(s)) / n)
    res = []
    for h in (1, 2, 3):
        g = df[df["i"] % h == 0].dropna(subset=[f"f{h}"])
        mh = g.groupby("coin")[f"f{h}"].mean()
        s = g[g["rc"]].copy()
        s["ex"] = s[f"f{h}"] - s["coin"].map(mh)
        for var in ("r1", "r3", "r7"):
            ss = s.dropna(subset=[var]).copy()
            ss["q"] = pd.qcut(ss[var], 4, labels=False)
            for q, gg in ss.groupby("q"):
                res.append({"h": h, "var": var, "q": q, "vmean": gg[var].mean(), "n": len(gg),
                            "days": gg["day"].nunique(), "ex%": 100 * gg["ex"].mean(), "t_cl": clt(gg)})
            res.append({"h": h, "var": var, "q": "spearman", "vmean": np.nan, "n": len(ss), "days": np.nan,
                        "ex%": np.nan, "t_cl": float(stats.spearmanr(np.log(ss[var]), ss["ex"])[0])})
    out["quartiles"] = pd.DataFrame(res)
    # h2, thinnest r3 quartile: by coin, year, and prior 3-day return sign
    g = df[df["i"] % 2 == 0].dropna(subset=["f2"])
    m2 = g.groupby("coin")["f2"].mean()
    s = g[g["rc"]].dropna(subset=["r3"]).copy()
    s["ex"] = s["f2"] - s["coin"].map(m2)
    cut = s["r3"].quantile(0.25)
    t = s[s["r3"] <= cut]
    def agg(x):
        return pd.Series({"n": len(x), "ex%": 100 * x["ex"].mean(), "t_cl": clt(x)})
    out["r3thin_q1_cut"] = float(cut)
    out["r3thin_by_coin"] = t.groupby("coin").apply(agg)
    out["r3thin_by_year"] = t.groupby("yr").apply(agg)
    t2 = t.copy(); t2["up3"] = np.where(t2["ret3"] > 0, "rose3", "fell3")
    out["r3thin_by_ret3sign"] = t2.groupby("up3").apply(agg)
    # explore/check: r3 thin within 7d-thin and 7d-not-thin
    s["r7thin"] = np.where(s["r7"] < 1, "r7<1", "r7>=1")
    s["r3q"] = pd.qcut(s["r3"], 4, labels=False)
    out["r3q_by_r7"] = s.groupby(["r7thin", "r3q"]).apply(agg)
    return out
