def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["f10"] = c.shift(-10) / c - 1
            b["f5"] = c.shift(-5) / c - 1
            b["p20"] = c / c.shift(20) - 1
            b["p10"] = c / c.shift(10) - 1
            b["p5"] = c / c.shift(5) - 1
            b["r1"] = c.pct_change()
            b["vol60"] = b["r1"].rolling(60, min_periods=20).std()
            b["p20z"] = b["p20"] / (b["vol60"] * np.sqrt(20))
            tr = b["regime_trend"].copy()
            prev = tr.where(tr.isin(["rising", "falling"])).ffill().shift(1)
            b["prev_state"] = prev.fillna("none")
            run = (tr != tr.shift()).cumsum()
            b["state_age"] = b.groupby(run).cumcount() + 1
            b["hi20"] = c / c.rolling(20).max() - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    hold = B[(B["pos"] % 10 == 0) & B["f10"].notna()].groupby("coin")["f10"].mean()
    B["ex"] = B["f10"] - B["coin"].map(hold)
    def summ(df, col="ex"):
        df = df[df[col].notna()]
        n = len(df)
        if n < 3: return pd.Series({"n": n, "mean": df[col].mean() if n else np.nan, "t": np.nan, "days": n})
        m = df[col].mean()
        dd = (df[col] - m).groupby(df["day"]).sum()
        se = np.sqrt((dd**2).sum()) / n
        return pd.Series({"n": n, "mean": m, "t": m/se if se > 0 else np.nan, "days": df["day"].nunique()})
    g = B[(B["pos"] % 10 == 0) & B["f10"].notna()].copy()
    out = {}
    C = g[g["regime_trend"] == "choppy"].copy()
    C["p20q"] = pd.qcut(C["p20"], 4)
    out["choppy: p20q x agit"] = C.groupby(["regime_agitation", "p20q"]).apply(summ).unstack(0) if False else C.groupby(["p20q","regime_agitation"]).apply(summ)
    out["choppy: by prev state"] = C.groupby("prev_state").apply(summ)
    C["neg20"] = np.where(C["p20"] < 0, "p20<0", "p20>=0")
    out["choppy: prev state x sign p20"] = C.groupby(["prev_state","neg20"]).apply(summ)
    out["choppy: by year"] = C.groupby("year").apply(summ)
    out["choppy: by coin"] = C.groupby("coin").apply(summ)
    C["ageq"] = pd.qcut(C["state_age"], 3, duplicates="drop")
    out["choppy: state age tercile"] = C.groupby("ageq").apply(summ)
    out["choppy: spearman p20 vs ex"] = round(stats.spearmanr(C["p20"], C["ex"], nan_policy="omit")[0], 4)
    # robustness: all 10 grid offsets, choppy, p20 quartile means
    res = []
    for off in range(10):
        G = B[(B["pos"] % 10 == off) & B["f10"].notna() & (B["regime_trend"] == "choppy")].copy()
        G["p20q"] = pd.qcut(G["p20"], 4, labels=["q1","q2","q3","q4"])
        s = G.groupby("p20q")["ex"].mean()
        s["neg_all"] = G.loc[G["p20"] < 0, "ex"].mean()
        s["pos_all"] = G.loc[G["p20"] >= 0, "ex"].mean()
        s["n"] = len(G)
        res.append(s.rename(off))
    out["choppy: grid offsets (means)"] = pd.DataFrame(res).round(4)
    # falling young with sharp rebound
    F = g[g["regime_trend"] == "falling"].copy()
    F["ageq"] = pd.qcut(F["state_age"], 2, labels=["young","old"])
    F["p10q"] = pd.qcut(F["p10"], 3, labels=["down","mid","up"])
    out["falling: state age half x p10 tercile"] = F.groupby(["ageq","p10q"]).apply(summ)
    out["falling young: by year, p10 up"] = F[(F["ageq"]=="young") & (F["p10q"]=="up")].groupby("year").apply(summ)
    # all regimes p20z
    g["zq"] = pd.qcut(g["p20z"], 5)
    out["all: p20z quintile"] = g.groupby("zq").apply(summ)
    return out
