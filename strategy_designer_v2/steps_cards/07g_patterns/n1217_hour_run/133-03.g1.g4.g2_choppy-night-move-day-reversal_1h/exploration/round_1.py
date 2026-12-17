def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]; days = data["days"]
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            d = df[["timestamp","close","regime_trend","regime_agitation","volume"]].copy().reset_index(drop=True)
            ts = pd.to_datetime(d["timestamp"], utc=True)
            d["hclose"] = (ts.dt.hour + 1) % 24
            d["wd"] = ts.dt.weekday
            c = d["close"]
            r4 = c / c.shift(4) - 1
            scale = r4.abs().rolling(720, min_periods=360).mean()
            d["m"] = r4 / scale
            d["fwd"] = c.shift(-24) / c - 1
            d["fwd4"] = c.shift(-4) / c - 1
            d["vol"] = d["volume"]
            d["day"] = (ts - pd.Timedelta(hours=1)).dt.floor("D").astype("int64")  # day of the close
            d["coin"] = coin; d["win"] = w
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    # coin drift over 24h on non-overlapping grid
    drift = {}
    for coin, wins in bars.items():
        vals = []
        for w, df in wins.items():
            c = df["close"].values
            idx = np.arange(0, len(c) - 24, 24)
            vals.append(c[idx + 24] / c[idx] - 1)
        drift[coin] = np.concatenate(vals).mean()
    A["ex"] = A["fwd"] - A["coin"].map(drift)
    A = A.dropna(subset=["m", "fwd"])

    def slope_t(sub, x="m", y="ex"):
        X = -sub[x].values; Y = sub[y].values
        Xc = X - X.mean(); Yc = Y - Y.mean()
        b = (Xc * Yc).sum() / (Xc ** 2).sum()
        e = Yc - b * Xc
        g = pd.Series(Xc * e).groupby(sub["day"].values).sum()
        G = len(g)
        se = np.sqrt((g ** 2).sum() * G / max(G - 1, 1)) / (Xc ** 2).sum()
        rev = (-np.sign(sub[x]) * sub[y])
        return pd.Series({"n": len(sub), "days": sub["day"].nunique(), "slope_bps": b * 1e4, "t": b / se,
                          "mean_rev_bps": rev.mean() * 1e4})

    out = {}
    # by hour of close, all regimes and choppy only
    out["by_hour_all"] = A.groupby("hclose").apply(slope_t)
    ch = A[A["regime_trend"] == "choppy"]
    out["by_hour_choppy"] = ch.groupby("hclose").apply(slope_t)
    # night (close at 3) by regime
    N = A[A["hclose"] == 3]
    N["reg"] = N["regime_trend"] + "_" + N["regime_agitation"]
    out["night_by_regime"] = N.groupby("reg").apply(slope_t)
    out["night_by_trend"] = N.groupby("regime_trend").apply(slope_t)
    # size buckets of |m| in all regimes, reversal mean
    N["q"] = pd.qcut(N["m"].abs(), 5, labels=False)
    out["night_rev_by_size_all"] = N.groupby("q").apply(lambda s: pd.Series({"absm": s["m"].abs().mean(), "rev_bps": (-np.sign(s["m"]) * s["ex"]).mean() * 1e4, "n": len(s)}))
    out["night_by_window"] = N[N["regime_trend"] == "choppy"].groupby("win").apply(slope_t)
    out["night_by_side_choppy"] = N[N["regime_trend"] == "choppy"].assign(up=lambda s: s["m"] > 0).groupby("up").apply(slope_t)
    # book daily returns
    D = []
    for coin, wins in days.items():
        for w, df in wins.items():
            x = df.copy(); x["coin"] = coin; x["win"] = w; D.append(x)
    D = pd.concat(D, ignore_index=True)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["book_by_weekday"] = D.groupby("wd")["book_return"].agg(["mean", "count"]).assign(mean=lambda s: s["mean"] * 1e4)
    return out
