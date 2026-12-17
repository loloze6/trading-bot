def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    drift = {}
    for coin, wins in bars.items():
        v = []
        for w, df in wins.items():
            c = df["close"].values
            i = np.arange(0, len(c) - 24, 24); v.append(c[i + 24] / c[i] - 1)
        drift[coin] = np.concatenate(v).mean()
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df[["timestamp", "close", "volume", "regime_trend", "regime_agitation"]].copy().reset_index(drop=True)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            d["hclose"] = (ts.dt.hour + 1) % 24
            c = d["close"]
            r4 = c / c.shift(4) - 1
            d["m4"] = r4 / r4.abs().rolling(720, min_periods=360).mean()
            v4 = d["volume"].rolling(4).sum()
            d["vrel"] = v4 / v4.rolling(720, min_periods=360).mean()
            d["ex24"] = c.shift(-24) / c - 1 - drift[coin]
            d["day"] = (ts - pd.Timedelta(hours=1)).dt.floor("D").astype("int64")
            d["coin"] = coin; d["win"] = w
            d["yr"] = ts.dt.year
            rows.append(d[d["hclose"].isin([1, 3, 12, 15, 18])])
    A = pd.concat(rows, ignore_index=True).dropna(subset=["m4", "ex24", "vrel"])

    def st(sub, x="m4", y="ex24"):
        if len(sub) < 20:
            return pd.Series({"n": len(sub), "days": np.nan, "slope_bps": np.nan, "t": np.nan, "rev_bps": np.nan})
        X = -sub[x].values; Y = sub[y].values
        Xc = X - X.mean(); Yc = Y - Y.mean()
        b = (Xc * Yc).sum() / (Xc ** 2).sum()
        e = Yc - b * Xc
        g = pd.Series(Xc * e).groupby(sub["day"].values).sum()
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / (Xc ** 2).sum()
        rv = -np.sign(sub[x]) * sub[y]
        return pd.Series({"n": len(sub), "days": G, "slope_bps": b * 1e4, "t": b / se, "rev_bps": rv.mean() * 1e4})

    out = {}
    N3 = A[A["hclose"] == 3]
    fa = N3[N3["regime_trend"] == "falling"].copy()
    out["falling_by_year"] = fa.groupby("yr").apply(st)
    fa["q"] = pd.qcut(fa["m4"].abs(), 5, labels=False)
    out["falling_by_size_q"] = fa.groupby("q").apply(lambda s: pd.Series({"absm": s["m4"].abs().mean(),
        "rev_bps": (-np.sign(s["m4"]) * s["ex24"]).mean() * 1e4, "n": len(s)}))
    out["falling_by_side"] = fa.assign(up=fa["m4"] > 0).groupby("up").apply(st)
    # high relative volume moves: interaction slope (m4 * vrel) in each trend, and by hour of day
    A["mv"] = A["m4"] * A["vrel"]
    out["m_times_vol_by_hour_trend"] = A.groupby(["hclose", "regime_trend"]).apply(lambda s: st(s, "mv"))
    ch = N3[N3["regime_trend"] == "choppy"].copy()
    ch["hv"] = ch["vrel"] > ch["vrel"].quantile(2 / 3)
    out["choppy_highvol_by_year"] = ch[ch["hv"]].groupby("yr").apply(st)
    # all regimes, night 03 close, high-volume tercile vs low
    N3 = N3.copy(); N3["vq"] = pd.qcut(N3["vrel"], 3, labels=["low", "mid", "high"])
    out["night_all_by_vol"] = N3.groupby("vq").apply(st)
    return out
