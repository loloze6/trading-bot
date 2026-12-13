def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            vr = v / v.rolling(30).mean()
            sma = c.rolling(20).mean()
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            stretch = (c - sma) / sma / sd
            ret5 = c / c.shift(5) - 1
            for h in (1, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"coin": coin, "w": w, "h": h, "ts": b["timestamp"].iloc[idx].values,
                                  "fwd": fwd.iloc[idx].values, "vr": vr.iloc[idx].values,
                                  "st": stretch.iloc[idx].values, "r5": ret5.iloc[idx].values,
                                  "tr": b["regime_trend"].iloc[idx].values,
                                  "ag": b["regime_agitation"].iloc[idx].values})
                rows.append(d)
    df = pd.concat(rows).dropna(subset=["fwd"])
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"]); df["ex"] = df["fwd"] - df["drift"]
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")

    def summ(g):
        g = g.dropna(subset=["ex"])
        n = len(g)
        if n < 5: return pd.Series({"n": n})
        m = g["ex"].mean()
        dev = (g["ex"] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev**2).sum()) / n
        return pd.Series({"n": n, "mean_ex_%": 100*m, "t_day": m/se if se > 0 else np.nan,
                          "mean_tot_%": 100*g["fwd"].mean()})
    out = {}
    rs = df[df["tr"] == "rising"].dropna(subset=["vr", "st"]).copy()
    rs["heavy"] = np.where(rs["vr"] > 1, "heavy", "light")
    rs["stq"] = pd.cut(rs["st"], [-np.inf, 0, 0.5, 1, 1.5, 2, np.inf])
    out["rising_by_h_heavy_stretch"] = rs.groupby(["h", "heavy", "stq"]).apply(summ)
    rs["vrq"] = pd.cut(rs["vr"], [0, 0.7, 1, 1.3, 1.8, 2.5, np.inf])
    out["rising_by_h_volratio"] = rs.groupby(["h", "vrq"]).apply(summ)
    hv = rs[(rs["heavy"] == "heavy") & (rs["st"] > 0)]
    out["heavy_up_by_coin_h1h5"] = hv[hv["h"].isin([1, 5])].groupby(["h", "coin"]).apply(summ)
    out["heavy_up_by_agitation"] = hv.groupby(["h", "ag"]).apply(summ)
    out["heavy_up_by_year_h1"] = hv[hv["h"] == 1].groupby(pd.to_datetime(hv[hv["h"]==1]["ts"]).dt.year).apply(summ)
    # correlation of stretch with ex in heavy rising
    cc = {}
    for h in (1, 3, 5, 10):
        g = hv[hv["h"] == h].dropna(subset=["ex"])
        cc[h] = stats.spearmanr(g["st"], g["ex"])[0]
    out["spearman_stretch_ex_heavy_up"] = pd.Series(cc)
    return out
