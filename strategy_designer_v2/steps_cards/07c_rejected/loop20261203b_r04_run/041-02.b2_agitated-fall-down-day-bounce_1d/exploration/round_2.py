def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        drift = {}
        for h in [1, 2, 3]:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rr.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            rng = (b["high"] - b["low"]).rolling(30, min_periods=20).mean()
            move = (c - c.shift(1)) / rng
            sd = (c / c.shift(1) - 1).rolling(30, min_periods=20).std()
            zmove = (c / c.shift(1) - 1) / sd
            clv = (b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            ts = pd.to_datetime(b["timestamp"])
            n = len(b)
            for i in range(n):
                if not reg.iloc[i] or np.isnan(move.iloc[i]) or move.iloc[i] >= 0:
                    continue
                d = dict(coin=coin, win=w, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                         move=move.iloc[i], z=zmove.iloc[i], clv=clv.iloc[i],
                         fc=b["forecast"].iloc[i], alloc=b["postRebalance_current_allocation"].iloc[i])
                for h in [1, 2, 3]:
                    d["f%d" % h] = (c.iloc[i + h] / c.iloc[i] - 1 - drift[h]) if i + h < n else np.nan
                    d["t%d" % h] = (c.iloc[i + h] / c.iloc[i] - 1) if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    def cl(s, col):
        s = s.dropna(subset=[col])
        g = s.groupby("day")[col].sum()
        m = s[col].mean()
        se = np.sqrt((((s.groupby("day")[col].apply(lambda x: (x - m).sum())) ** 2).sum())) / len(s)
        return pd.Series({"n": len(s), "days": s["day"].nunique(), "mean%": 100 * m, "t_day": m / se if se > 0 else np.nan})
    df["tq"] = pd.qcut(df["move"], 3, labels=["big", "mid", "small"])
    for h in [1, 2, 3]:
        out["down days by fall tercile, excess %dd (overlapping, day-clustered)" % h] = df.groupby("tq").apply(lambda g: cl(g, "f%d" % h))
    out["down days by fall tercile, total 1d"] = df.groupby("tq").apply(lambda g: cl(g, "t1"))
    out["corr with f1: move, z, recorded forecast"] = pd.Series({
        "move": df["move"].corr(df["f1"]), "z": df["z"].corr(df["f1"]), "forecast": df["fc"].corr(df["f1"]),
        "move_vs_forecast": df["move"].corr(df["fc"]), "alloc_vs_move": df["alloc"].corr(df["move"])})
    df["fq"] = pd.qcut(df["fc"].rank(method="first"), 3, labels=["low fc", "mid fc", "high fc"])
    t = df.groupby("fq").apply(lambda g: cl(g, "f1"))
    t["move_mean"] = df.groupby("fq")["move"].mean()
    out["by recorded forecast tercile f1"] = t
    big = df[df.tq == "big"]
    out["big falls by coin f1"] = big.groupby("coin").apply(lambda g: cl(g, "f1"))
    out["big falls by year f1"] = big.groupby("year").apply(lambda g: cl(g, "f1"))
    out["big falls by window-half f1"] = big.assign(wh=big["win"].str[1:].astype(int) <= 15).groupby("wh").apply(lambda g: cl(g, "f1"))
    big2 = big.copy(); big2["lowclose"] = big2["clv"] < big2["clv"].median()
    out["big falls by close location half f1, f2"] = pd.concat([big2.groupby("lowclose").apply(lambda g: cl(g, "f1")).add_suffix("_1"), big2.groupby("lowclose").apply(lambda g: cl(g, "f2")).add_suffix("_2")], axis=1)
    s = df.dropna(subset=["f1"])
    lr = stats.linregress(-s["move"], s["f1"])
    out["slope f1 on fall size (down days)"] = pd.Series({"slope%": 100 * lr.slope, "t": lr.slope / lr.stderr, "n": len(s)})
    lr = stats.linregress(-s["z"].fillna(0), s["f1"])
    out["slope f1 on z-fall (down days)"] = pd.Series({"slope%": 100 * lr.slope, "t": lr.slope / lr.stderr})
    return out
