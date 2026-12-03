def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    H = (2, 3, 4, 5)
    for coin, wins in data["bars"].items():
        for h in H:
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    allr.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = (np.mean(allr), np.std(allr))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            rng = (b["high"] - b["low"])
            mr = rng.rolling(20, min_periods=20).mean()
            ratio = rng / mr
            loc = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            ret1 = b["close"] / b["close"].shift(1) - 1
            c = b["close"].values
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            for h in H:
                for i in range(0, n - h, h):
                    if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "agitated":
                        continue
                    if np.isnan(ratio[i]) or np.isnan(loc[i]):
                        continue
                    r = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, win=w, h=h, ratio=ratio[i], loc=loc[i], up=bool(ret1[i] > 0),
                                     ret=r, unus=r - drift[(coin, h)][0], strength=(r - drift[(coin, h)][0]) / drift[(coin, h)][1],
                                     day=ts[i].normalize(), year=ts[i].year))
    df = pd.DataFrame(rows)
    df["half"] = np.where(df["loc"] < 0.5, "low", "high")
    df["wide"] = np.where(df["ratio"] > df.groupby("h")["ratio"].transform("median"), "wide", "narrow")
    df["ratioq"] = df.groupby("h")["ratio"].transform(lambda s: pd.qcut(s, 4, labels=False))

    def summ(g):
        m = g["unus"].mean()
        dev = g["unus"] - m
        ds = dev.groupby(g["day"]).sum()
        se = np.sqrt((ds ** 2).sum()) / len(g)
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean_unus=m, t=m / se if se > 0 else np.nan,
                              strength=g["strength"].mean(), mean_total=g["ret"].mean()))
    out = {}
    out["h_wide"] = df.groupby(["h", "wide"]).apply(summ)
    out["h_wide_half"] = df.groupby(["h", "wide", "half"]).apply(summ)
    out["h_wide_up"] = df.groupby(["h", "wide", "up"]).apply(summ)
    d3 = df[df.h == 3]
    out["h3_wide_coin"] = d3[d3.wide == "wide"].groupby("coin").apply(summ)
    out["h3_wide_year"] = d3[d3.wide == "wide"].groupby("year").apply(summ)
    out["h3_wide_win"] = d3[d3.wide == "wide"].groupby("win").apply(summ)
    out["spearman_ratio_unus_lowclose"] = df[df.half == "low"].groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g["ratio"], g["unus"]), index=["rho", "p"]))
    out["spearman_ratio_unus_upday"] = df[df.up].groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g["ratio"], g["unus"]), index=["rho", "p"]))
    out["spearman_ratio_unus_all"] = df.groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g["ratio"], g["unus"]), index=["rho", "p"]))
    return out
