def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (1, 3, 5, 10):
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    allr.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = (np.mean(allr), np.std(allr)) if allr else (np.nan, np.nan)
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
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "agitated":
                        continue
                    if np.isnan(ratio[i]) or np.isnan(loc[i]):
                        continue
                    r = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, win=w, h=h, ratio=ratio[i], loc=loc[i], up=ret1[i] > 0,
                                     ret=r, unus=r - drift[(coin, h)][0], day=ts[i].normalize(), year=ts[i].year))
    df = pd.DataFrame(rows)
    df["ratioq"] = df.groupby("h")["ratio"].transform(lambda s: pd.qcut(s, 4, labels=False))
    df["half"] = np.where(df["loc"] < 0.5, "low", "high")

    def summ(g):
        dd = g.groupby("day")["unus"].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) * len(dd) / len(g) * len(g) / len(dd) if len(dd) > 1 else np.nan
        # day-clustered t: mean over cases with SE from day sums
        m = g["unus"].mean()
        se = np.sqrt(((dd - dd.index.map(lambda d: 0)) ** 0).sum()) if False else None
        dev = g["unus"] - m
        ds = dev.groupby(g["day"]).sum()
        se = np.sqrt((ds ** 2).sum()) / len(g)
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean_unus=m, t=m / se if se > 0 else np.nan,
                              mean_total=g["ret"].mean()))
    out = {}
    out["by_h_ratioq"] = df.groupby(["h", "ratioq"]).apply(summ)
    out["by_h_half_wide"] = df[df["ratioq"] == 3].groupby(["h", "half"]).apply(summ)
    out["by_h_half_all"] = df.groupby(["h", "half"]).apply(summ)
    d5 = df[df.h == 5]
    out["h5_coin_half"] = d5.groupby(["coin", "half"]).apply(summ)
    out["h5_year"] = d5.groupby(["year", "half"]).apply(summ)
    out["h5_up_ratioq"] = d5.groupby(["up", "ratioq"]).apply(summ)
    out["corr_ratio_unus_by_h"] = df.groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g["ratio"], g["unus"]), index=["rho", "p"]))
    out["corr_loc_unus_by_h"] = df.groupby("h").apply(lambda g: pd.Series(stats.spearmanr(g["loc"], g["unus"]), index=["rho", "p"]))
    return out
