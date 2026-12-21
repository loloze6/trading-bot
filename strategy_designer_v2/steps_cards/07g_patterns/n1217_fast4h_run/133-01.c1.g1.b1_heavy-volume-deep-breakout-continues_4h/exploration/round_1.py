def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            if len(b) < 50: continue
            h, l, c, o, v = b["high"], b["low"], b["close"], b["open"], b["volume"]
            ph = h.shift(1).rolling(6).max(); pl = l.shift(1).rolling(6).min()
            rng = (h - l); mr = rng.shift(1).rolling(30).mean()
            vr = v / v.shift(1).rolling(30).mean()
            fwd = c.shift(-3) / c - 1
            r1d = c / c.shift(6) - 1
            r5d = c / c.shift(30) - 1
            vol30 = (c.pct_change()).rolling(30).std()
            vol180 = (c.pct_change()).rolling(180).std()
            ts = pd.to_datetime(b["timestamp"], utc=True, errors="coerce")
            idx = np.arange(0, len(b), 3)
            d = pd.DataFrame({
                "coin": coin, "w": w,
                "fwd": fwd.values[idx],
                "bo": ((c - ph) / mr).values[idx],
                "sw_up_depth": ((h - ph) / mr).values[idx],
                "sw_dn_depth": ((pl - l) / mr).values[idx],
                "bd": ((pl - c) / mr).values[idx],
                "vr": vr.values[idx],
                "barret": ((c - o) / mr).values[idx],
                "r1d": (r1d / (vol30 * np.sqrt(6))).values[idx],
                "r5d": (r5d / (vol30 * np.sqrt(30))).values[idx],
                "volrel": (vol30 / vol180).values[idx],
                "hour": ts.dt.hour.values[idx], "wd": ts.dt.weekday.values[idx],
                "day": ts.dt.floor("D").values[idx],
                "trend": b["regime_trend"].values[idx], "agit": b["regime_agitation"].values[idx],
                "c": c.values[idx], "ph": ph.values[idx], "pl": pl.values[idx],
                "hi": h.values[idx], "lo": l.values[idx],
                "fc": b["forecast"].values[idx],
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D.dropna(subset=["fwd", "bo", "vr", "r1d", "volrel"])
    D["drift"] = D.groupby("coin")["fwd"].transform("mean")
    D["ex"] = D["fwd"] - D["drift"]
    D["sweep_up"] = (D["hi"] > D["ph"]) & (D["c"] < D["ph"])
    D["sweep_dn"] = (D["lo"] < D["pl"]) & (D["c"] > D["pl"])
    D["bk_up"] = D["c"] > D["ph"]
    D["bk_dn"] = D["c"] < D["pl"]
    def st(g, col="ex"):
        x = g[col]; n = len(x)
        if n < 5: return pd.Series({"n": n, "mean%": np.nan, "t": np.nan, "days": 0})
        dev = x - x.mean()
        ds = dev.groupby(g["day"]).sum()
        se = np.sqrt((ds**2).sum()) / n
        return pd.Series({"n": n, "mean%": 100*x.mean(), "t": x.mean()/se if se > 0 else np.nan, "days": g["day"].nunique()})
    out = {}
    D["situ"] = np.select([D.sweep_up, D.sweep_dn, D.bk_up, D.bk_dn], ["sweep_up", "sweep_dn", "close_above", "close_below"], "inside")
    out["by situation"] = D.groupby("situ").apply(st)
    D["vrq"] = pd.qcut(D["vr"], 5, labels=False)
    out["situation x volume quintile"] = D.groupby(["situ", "vrq"]).apply(st).reset_index().pivot(index="situ", columns="vrq", values="t")
    out["situation x volume quintile mean%"] = D.groupby(["situ", "vrq"]).apply(st).reset_index().pivot(index="situ", columns="vrq", values="mean%")
    up = D[D.bk_up].copy(); up["q"] = pd.qcut(up["bo"], 4, labels=False)
    out["close_above by distance quartile"] = up.groupby("q").apply(st)
    dn = D[D.bk_dn].copy(); dn["q"] = pd.qcut(dn["bd"], 4, labels=False)
    out["close_below by distance quartile"] = dn.groupby("q").apply(st)
    D["r1dq"] = pd.qcut(D["r1d"], 10, labels=False)
    out["1-day scaled return decile"] = D.groupby("r1dq").apply(st)
    D["r5dq"] = pd.qcut(D["r5d"], 10, labels=False)
    out["5-day scaled return decile"] = D.groupby("r5dq").apply(st)
    D["vq"] = pd.qcut(D["volrel"], 5, labels=False)
    out["vol ratio 30/180 quintile"] = D.groupby("vq").apply(st)
    out["by regime"] = D.groupby(["trend", "agit"]).apply(st)
    out["close_above by regime"] = D[D.bk_up].groupby(["trend", "agit"]).apply(st)
    out["close_below by regime"] = D[D.bk_dn].groupby(["trend", "agit"]).apply(st)
    out["by hour"] = D.groupby("hour").apply(st)
    out["by weekday"] = D.groupby("wd").apply(st)
    out["in position (fc>0) vs not"] = D.groupby(D["fc"] > 0).apply(st)
    return out
