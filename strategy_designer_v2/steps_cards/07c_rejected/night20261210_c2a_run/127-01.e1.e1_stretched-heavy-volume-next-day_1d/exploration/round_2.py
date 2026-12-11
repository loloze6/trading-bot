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
            for h in (1, 3):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                rows.append(pd.DataFrame({"coin": coin, "h": h, "ts": b["timestamp"].iloc[idx].values,
                    "fwd": fwd.iloc[idx].values, "vr": vr.iloc[idx].values, "st": stretch.iloc[idx].values,
                    "r1": r1.iloc[idx].values, "tr": b["regime_trend"].iloc[idx].values}))
    df = pd.concat(rows).dropna(subset=["fwd"])
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"]); df["ex"] = df["fwd"] - df["drift"]
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")
    def summ(g):
        g = g.dropna(subset=["ex"]); n = len(g)
        if n < 5: return pd.Series({"n": n})
        m = g["ex"].mean(); dev = (g["ex"] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev**2).sum()) / n
        return pd.Series({"n": n, "mean_ex_%": 100*m, "t_day": m/se, "mean_tot_%": 100*g["fwd"].mean()})
    def slope(g):
        g = g.dropna(subset=["ex", "vr"]); x = np.log(g["vr"]); y = g["ex"]
        xc = x - x.mean(); b = (xc*y).sum()/(xc**2).sum(); e = y - y.mean() - b*xc
        sc = (xc*e).groupby(g["day"]).sum(); G = len(sc)
        se = np.sqrt((sc**2).sum()*G/(G-1))/(xc**2).sum()
        return pd.Series({"n": len(g), "slope_logvr_%": 100*b, "t_day": b/se})
    rs = df[df["tr"] == "rising"].dropna(subset=["vr", "st", "r1"]).copy()
    rs["vrq"] = pd.cut(rs["vr"], [0, 1, 1.5, 2.5, np.inf])
    rs["dayup"] = np.where(rs["r1"] > 0, "up", "down")
    rs["above"] = np.where(rs["st"] > 0, "above", "below")
    out = {}
    out["vr_by_dayup"] = rs.groupby(["h", "dayup", "vrq"]).apply(summ)
    out["vr_by_above"] = rs.groupby(["h", "above", "vrq"]).apply(summ)
    out["slope_logvr_all"] = rs.groupby("h").apply(slope)
    out["slope_logvr_dayup"] = rs.groupby(["h", "dayup"]).apply(slope)
    rs["yr"] = pd.to_datetime(rs["ts"]).dt.year
    out["slope_logvr_year_h3"] = rs[rs["h"] == 3].groupby("yr").apply(slope)
    out["slope_logvr_coin_h1"] = rs[rs["h"] == 1].groupby("coin").apply(slope)
    return out
