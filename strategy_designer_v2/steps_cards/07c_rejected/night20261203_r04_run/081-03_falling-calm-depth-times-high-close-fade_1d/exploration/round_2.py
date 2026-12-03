def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["loc"] = (b["close"] - b["low"]) / rng
            b["ret60"] = b["close"] / b["close"].shift(60) - 1
            b["dayret"] = b["close"] / b["close"].shift(1) - 1
            b["vol20"] = b["dayret"].rolling(20, min_periods=10).std()
            b["zday"] = b["dayret"] / b["vol20"]
            b["pos"] = np.arange(len(b))
            for h in [1, 2]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    for h in [1, 2]:
        d = df[df["pos"] % h == 0].groupby("coin")[f"f{h}"].mean()
        df[f"u{h}"] = df[f"f{h}"] - df["coin"].map(d)
    fc = df[(df["regime_trend"] == "falling") & (df["regime_agitation"] == "calm")].copy()

    def tday(x, col, w=None):
        x = x.dropna(subset=[col])
        if w is None:
            m = x[col].mean(); dev = (x[col] - m).groupby(x["day"]).sum()
            se = np.sqrt((dev ** 2).sum()) / len(x)
        else:
            ww = x[w].abs(); m = (x[col] * ww).sum() / ww.sum()
            dev = ((x[col] - m) * ww).groupby(x["day"]).sum()
            se = np.sqrt((dev ** 2).sum()) / ww.sum()
        return pd.Series({"mean_pct": m * 100, "t": m / se, "n": len(x), "days": x["day"].nunique()})

    # strategy cases
    cs = fc[fc["forecast"] < 0]
    out["strategy cases: raw unusual h1, unweighted / weighted"] = pd.DataFrame({"unw": tday(cs, "u1"), "w": tday(cs, "u1", "forecast")})
    out["strategy cases by forecast tercile"] = cs.assign(q=pd.qcut(cs["forecast"].abs(), 3, labels=["small", "mid", "large"])).groupby("q").apply(lambda g: tday(g, "u1"))
    out["falling calm bars with forecast 0 and loc>=0.5"] = tday(fc[(fc["forecast"] == 0) & (fc["loc"] >= 0.5)], "u1")
    # dayret grading in falling calm
    x = fc.dropna(subset=["zday"]).copy()
    x["q"] = pd.qcut(x["zday"], 5, labels=False)
    out["falling calm: h1 unusual by day-return (vol-scaled) quintile"] = x.groupby("q").apply(lambda g: tday(g, "u1"))
    x2 = x[x["pos"] % 2 == 0]
    out["falling calm: h2 unusual by day-return quintile"] = x2.groupby("q").apply(lambda g: tday(g, "u2"))
    # up day closing high, graded by z
    up = x[(x["dayret"] > 0)].copy()
    up["sig"] = up["zday"] * up["loc"]
    up["q"] = pd.qcut(up["sig"], 3, labels=["small", "mid", "large"])
    out["up days: h1 unusual by zday*loc tercile"] = up.groupby("q").apply(lambda g: tday(g, "u1"))
    out["up days: zday*loc weighted, h1"] = tday(up, "u1", "sig")
    out["up days zday*loc weighted by coin"] = up.groupby("coin").apply(lambda g: tday(g, "u1", "sig"))
    out["up days zday*loc weighted by year"] = up.groupby("year").apply(lambda g: tday(g, "u1", "sig"))
    out["spearman u1 vs zday, by coin"] = x.groupby("coin").apply(lambda g: pd.Series({"rho": stats.spearmanr(g["zday"], g["u1"], nan_policy="omit")[0], "n": len(g)}))
    # outside falling calm, same pattern?
    oth = df[~((df["regime_trend"] == "falling") & (df["regime_agitation"] == "calm"))].dropna(subset=["zday", "u1"])
    out["spearman u1 vs zday: falling calm vs other bars"] = pd.Series({"fc": stats.spearmanr(x["zday"], x["u1"], nan_policy="omit")[0], "other": stats.spearmanr(oth["zday"], oth["u1"])[0], "n_other": len(oth)})
    return out
