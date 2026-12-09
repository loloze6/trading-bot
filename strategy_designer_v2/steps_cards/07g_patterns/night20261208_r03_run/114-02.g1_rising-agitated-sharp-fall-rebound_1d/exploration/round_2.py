def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c / c.shift(1) - 1
            sd20 = r.rolling(20, min_periods=20).std()
            v = b["volume"].astype(float)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            df = pd.DataFrame({
                "coin": coin, "win": w, "wn": int(w[1:]), "ts": ts, "r": r,
                "nxt": c.shift(-1) / c - 1, "nxt3": c.shift(-3) / c - 1,
                "z": r / sd20.shift(1),
                "volrel": np.log(v / v.rolling(60, min_periods=30).median().shift(1)),
                "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                "pos": b["postRebalance_current_allocation"].astype(float),
                "pos_i": np.arange(len(b)),
            })
            # close location in the day's range
            rng = (b["high"] - b["low"]).astype(float)
            df["cloc"] = ((b["close"] - b["low"]) / rng.replace(0, np.nan)).astype(float)
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["ex"] = d["nxt"] - d["coin"].map(d.groupby("coin")["nxt"].mean())
    # 3-day drift on non-overlapping grid
    d["ex3"] = d["nxt3"] - d["coin"].map(d[d["pos_i"] % 3 == 0].groupby("coin")["nxt3"].mean())
    d["day"] = d["ts"].dt.floor("D")
    d["wd"] = d["ts"].dt.weekday

    def ct(sub, col="ex"):
        s = sub.dropna(subset=[col])
        if len(s) < 5:
            return pd.Series({"n": len(s), "mean%": np.nan, "t": np.nan, "days": 0})
        dev = s[col]
        g = dev.groupby(s["day"]).sum()
        K = len(g); N = len(s)
        se = np.sqrt((g - dev.mean() * s.groupby("day").size()).pow(2).sum() * K / max(K - 1, 1)) / N
        return pd.Series({"n": N, "mean%": dev.mean() * 100, "t": dev.mean() / se if se > 0 else np.nan, "days": K})

    out = {}
    dn = d[(d["r"] < 0)].dropna(subset=["volrel", "ex"]).copy()
    dn["vq"] = pd.qcut(dn["volrel"], 5, labels=["v1", "v2", "v3", "v4", "v5"])
    out["down days by volume quintile (down-day cut)"] = dn.groupby("vq", observed=True).apply(ct)
    dn["zq"] = pd.qcut(dn["z"], 3, labels=["deep", "mid", "shallow"])
    out["down days zq x vq"] = dn.groupby(["zq", "vq"], observed=True).apply(ct)["mean%"].unstack()
    out["down days zq x vq t"] = dn.groupby(["zq", "vq"], observed=True).apply(ct)["t"].unstack()
    # graded signal: fall size x volume surprise
    dn["sig"] = (-dn["z"]).clip(lower=0) * dn["volrel"].clip(lower=0)
    s = dn[dn["sig"] > 0]
    out["graded signal corr with ex"] = pd.Series({"n": len(s), "spearman": s["sig"].corr(s["ex"], method="spearman"),
        "pearson": s["sig"].corr(s["ex"])})
    hv = dn[dn["vq"] == "v5"]
    hv = hv.assign(half=np.where(hv["wn"] <= 12, "w1-12", "w13-18"))
    out["high-vol down by window half"] = hv.groupby("half").apply(ct)
    out["high-vol down by coin"] = hv.groupby("coin").apply(ct)
    out["high-vol down by regime"] = hv.groupby("reg").apply(ct)
    hv3 = hv[hv["pos_i"] % 3 == 0]
    out["high-vol down 3-day grid"] = ct(hv3, "ex3").to_frame().T
    out["high-vol down by close location"] = hv.groupby(pd.cut(hv["cloc"], [0, .33, .67, 1.0001], include_lowest=True), observed=True).apply(ct)
    up = d[d["r"] > 0].dropna(subset=["volrel", "ex"]).copy()
    up["vq"] = pd.qcut(up["volrel"], 5, labels=["v1", "v2", "v3", "v4", "v5"])
    out["up days by volume quintile"] = up.groupby("vq", observed=True).apply(ct)
    # book: days around its largest gains/losses
    br = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            br.append(t.assign(coin=coin))
    bd = pd.concat(br)
    out["book daily return quantiles %"] = (bd["book_return"].describe(percentiles=[.01, .05, .95, .99]) * 100)
    return out
