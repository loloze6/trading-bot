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
            b["p5"] = c / c.shift(5) - 1
            b["p10"] = c / c.shift(10) - 1
            b["p20"] = c / c.shift(20) - 1
            b["r1"] = c.pct_change()
            b["vol20"] = b["r1"].rolling(20).std()
            b["z1"] = b["r1"] / b["vol20"].shift(1)
            b["dd60"] = c / c.rolling(60, min_periods=20).max() - 1
            b["age"] = -b.get("debug_info.components.fall_age.last_history_value", np.nan)
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b[["coin","win","pos","f10","f5","p5","p10","p20","r1","vol20","z1","dd60","age",
                           "regime_trend","regime_agitation","wd","year","timestamp"]])
    B = pd.concat(rows, ignore_index=True)
    g = B[(B["pos"] % 10 == 0) & B["f10"].notna()].copy()
    hold = g.groupby("coin")["f10"].mean()
    g["ex"] = g["f10"] - g["coin"].map(hold)
    g["day"] = pd.to_datetime(g["timestamp"]).dt.floor("D")
    def summ(df, col="ex"):
        x = df[col].dropna()
        d = df.groupby("day")[col].sum() if len(x) else x
        n = len(x)
        if n < 3: return pd.Series({"n": n, "mean": x.mean() if n else np.nan, "t": np.nan})
        # day-clustered t
        dd = (df[col] - x.mean()).groupby(df["day"]).sum()
        se = np.sqrt((dd**2).sum()) / n
        return pd.Series({"n": n, "mean": x.mean(), "t": x.mean()/se if se > 0 else np.nan, "days": df["day"].nunique()})
    out = {}
    out["regime x agit"] = g.groupby(["regime_trend","regime_agitation"]).apply(summ)
    F = g[g["regime_trend"] == "falling"].copy()
    F["ageq"] = pd.qcut(F["age"], 4, duplicates="drop")
    out["falling: age quartile"] = F.groupby("ageq").apply(summ)
    out["falling: age q x agit"] = F.groupby(["ageq","regime_agitation"]).apply(summ)
    F["p10q"] = pd.qcut(F["p10"], 4)
    out["falling: past10 quartile"] = F.groupby("p10q").apply(summ)
    F["young"] = np.where(F["age"] <= F["age"].median(), "young", "old")
    out["falling: young/old x past10 q"] = F.groupby(["young","p10q"]).apply(summ)
    F["ddq"] = pd.qcut(F["dd60"], 4)
    out["falling: dd60 quartile"] = F.groupby(["ddq"]).apply(summ)
    F["volq"] = pd.qcut(F["vol20"], 4)
    out["falling: vol20 quartile"] = F.groupby("volq").apply(summ)
    for reg in ["rising","choppy","falling"]:
        G = g[g["regime_trend"] == reg].copy()
        if len(G) > 40:
            G["p20q"] = pd.qcut(G["p20"], 4, duplicates="drop")
            out[f"{reg}: past20 quartile"] = G.groupby("p20q").apply(summ)
    # all-regime: large 1-day moves (non-overlapping grid already)
    g["zq"] = pd.cut(g["z1"], [-99,-2,-1,1,2,99])
    out["all: 1d z-move bucket"] = g.groupby("zq").apply(summ)
    out["falling corr age vs ex (spearman)"] = round(stats.spearmanr(F["age"], F["ex"], nan_policy="omit")[0], 4)
    # book
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; D.append(d)
    D = pd.concat(D); D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    D["year"] = pd.to_datetime(D["day"]).dt.year
    bk = D.groupby("day").agg(br=("book_return","mean"), cr=("coin_return","mean"))
    bk["year"] = pd.to_datetime(bk.index).year; bk["wd"] = pd.to_datetime(bk.index).weekday
    out["book by year (bps)"] = bk.groupby("year")[["br","cr"]].mean().mul(1e4).round(2).assign(n=bk.groupby("year").size())
    out["book by window"] = D.groupby("win").agg(br=("book_return","mean"), cr=("coin_return","mean"), n=("book_return","size")).mul([1e4,1e4,1]).round(2)
    out["book by weekday (bps)"] = bk.groupby("wd")[["br","cr"]].mean().mul(1e4).round(2)
    out["falling by year"] = F.groupby("year").apply(summ)
    return out
