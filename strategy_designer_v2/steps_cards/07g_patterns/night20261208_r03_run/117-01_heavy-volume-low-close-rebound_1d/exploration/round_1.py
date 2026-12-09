def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; v = b["volume"]
            b["coin"] = coin; b["win"] = w
            b["pos"] = np.arange(len(b))
            b["r0"] = c / c.shift(1) - 1
            b["r1"] = c.shift(-1) / c - 1
            b["r3"] = c.shift(-3) / c - 1
            rng = (h - l).replace(0, np.nan)
            b["clv_low"] = (h - c) / rng          # 1 = close at low
            b["vr"] = v / v.shift(1).rolling(20, min_periods=15).mean()
            b["vol20"] = b["r0"].rolling(20, min_periods=15).std()
            b["z0"] = b["r0"] / b["vol20"].shift(1)
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["alloc"] = b["postRebalance_current_allocation"]
            b["gain"] = b["alloc"] * b["r1"]
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    mu1 = d.groupby("coin")["r1"].mean(); mu3 = d[d["pos"] % 3 == 0].groupby("coin")["r3"].mean()
    d["x1"] = d["r1"] - d["coin"].map(mu1)
    d["x3"] = d["r3"] - d["coin"].map(mu3)

    def tday(df, col):
        df = df.dropna(subset=[col])
        if len(df) < 10: return (len(df), np.nan, np.nan)
        dev = df.groupby("timestamp")[col].sum()
        n = len(df); m = df[col].mean()
        # day-clustered SE of mean
        g = df.groupby("timestamp")[col].apply(lambda s: (s - m).sum())
        se = np.sqrt((g ** 2).sum()) / n
        return (n, m * 100, m / se if se > 0 else np.nan)

    def table(df, by, col="x1"):
        out = {}
        for k, g in df.groupby(by, observed=True):
            n, m, t = tday(g, col)
            out[k] = {"n": n, "mean%": round(m, 3), "t": round(t, 2)}
        return pd.DataFrame(out).T

    res = {}
    dn = d[d["r0"] < 0].dropna(subset=["clv_low", "vr", "x1"]).copy()
    up = d[d["r0"] > 0].dropna(subset=["clv_low", "vr", "x1"]).copy()
    dn["prod"] = dn["clv_low"] * dn["vr"]
    dn["q_prod"] = pd.qcut(dn["prod"], 5, labels=False)
    dn["q_clv"] = pd.qcut(dn["clv_low"], 3, labels=False)
    dn["q_vr"] = pd.qcut(dn["vr"], 3, labels=False)
    res["down: next-day excess by product quintile"] = table(dn, "q_prod")
    res["down: by clv tercile x vol tercile"] = table(dn, ["q_clv", "q_vr"])
    up["clv_high"] = 1 - up["clv_low"]
    up["q_clvh"] = pd.qcut(up["clv_high"], 3, labels=False)
    up["q_vr"] = pd.qcut(up["vr"], 3, labels=False)
    res["up: by close-near-high tercile x vol tercile"] = table(up, ["q_clvh", "q_vr"])
    allb = d.dropna(subset=["z0", "x1"]).copy()
    allb["q_z"] = pd.qcut(allb["z0"], 10, labels=False)
    res["all: next-day excess by scaled day move decile"] = table(allb, "q_z")
    top = dn[dn["q_prod"] == 4]
    res["down top-fifth product: by regime"] = table(top, ["regime_trend", "regime_agitation"])
    res["down all: by regime"] = table(dn, ["regime_trend", "regime_agitation"])
    res["down top-fifth: by weekday of signal"] = table(top, "wd")
    g3 = dn[dn["pos"] % 3 == 0]
    res["down grid3: 3-day excess by product quintile"] = table(g3, "q_prod", "x3")
    # book
    bk = d.dropna(subset=["gain"])
    res["book bar gain by regime"] = bk.groupby(["regime_trend", "regime_agitation"])["gain"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"] * 1e4)
    # all bars by regime
    res["all bars next-day excess by regime"] = table(d.dropna(subset=["x1"]), ["regime_trend", "regime_agitation"])
    return res
