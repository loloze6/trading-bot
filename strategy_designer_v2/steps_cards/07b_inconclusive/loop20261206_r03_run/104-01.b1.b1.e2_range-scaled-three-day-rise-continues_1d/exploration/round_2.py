def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    hold = {}
    rows = []
    for coin, wins in bars.items():
        for H in [3, 5, 7, 10]:
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - H, H):
                    allr.append(c[i + H] / c[i] - 1)
            hold[(coin, H)] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            for H in [3, 5, 7, 10]:
                for i in range(0, n - H, H):
                    if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "agitated":
                        continue
                    rows.append(dict(coin=coin, win=w, H=H, day=b.loc[i, "timestamp"],
                                     f=b.loc[i, "forecast"], ex=c[i + H] / c[i] - 1 - hold[(coin, H)]))
    d = pd.DataFrame(rows).dropna(subset=["f", "ex"])
    d["year"] = pd.to_datetime(d["day"]).dt.year
    def mean_t(g):
        s = g.groupby("day")["ex"].sum(); k = g.groupby("day")["ex"].size()
        m = g["ex"].mean()
        dev = (g["ex"] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(g)
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean=m, t=m / se if se > 0 else np.nan))
    def slope_t(g):
        if len(g) < 10: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        X = g["f"] - g["f"].mean(); y = g["ex"] - g["ex"].mean()
        b1 = (X * y).sum() / (X ** 2).sum(); e = y - b1 * X
        sc = (X * e).groupby(g["day"]).sum()
        se = np.sqrt((sc ** 2).sum()) / (X ** 2).sum()
        return pd.Series(dict(n=len(g), slope=b1, t=b1 / se))
    out = {}
    d["grp"] = np.where(d["f"] > 15, "f>15", np.where(d["f"] > 0, "0<f<=15", "f=0"))
    out["mean_excess_by_group_horizon"] = d.groupby(["H", "grp"]).apply(mean_t).round(4)
    out["slope_by_horizon"] = d.groupby("H").apply(slope_t).round(4)
    d10 = d[d.H == 10]
    out["H10_slope_by_coin"] = d10.groupby("coin").apply(slope_t).round(4)
    out["H10_slope_by_year"] = d10.groupby("year").apply(slope_t).round(4)
    d3 = d[d.H == 3]
    out["H3_top_by_year"] = d3[d3.f > 15].groupby("year").apply(mean_t).round(4)
    out["H3_top_by_coin"] = d3[d3.f > 15].groupby("coin").apply(mean_t).round(4)
    return out
