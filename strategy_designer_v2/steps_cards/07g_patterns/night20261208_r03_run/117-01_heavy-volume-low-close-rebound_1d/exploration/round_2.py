def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.sort_values("timestamp").reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; v = b["volume"]
            b["coin"] = coin; b["win"] = w
            b["pos"] = np.arange(len(b))
            b["r0"] = c / c.shift(1) - 1
            b["r1"] = c.shift(-1) / c - 1
            b["r2"] = c.shift(-2) / c - 1
            rng = (h - l).replace(0, np.nan)
            b["clv_low"] = (h - c) / rng
            b["vr"] = v / v.shift(1).rolling(20, min_periods=15).mean()
            b["vol20"] = b["r0"].rolling(20, min_periods=15).std()
            b["z0"] = b["r0"] / b["vol20"].shift(1)
            b["wr"] = rng / c.shift(1) / b["vol20"].shift(1)
            b["alloc"] = b["postRebalance_current_allocation"]
            b["fc"] = b["forecast"]
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    mu1 = d.groupby("coin")["r1"].mean()
    d["x1"] = d["r1"] - d["coin"].map(mu1)
    g2 = d[d["pos"] % 2 == 0]
    mu2 = g2.groupby("coin")["r2"].mean()
    d["x2"] = d["r2"] - d["coin"].map(mu2)

    def tday(df, col):
        df = df.dropna(subset=[col])
        n = len(df)
        if n < 10: return (n, np.nan, np.nan)
        m = df[col].mean()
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
    dn = d[d["r0"] < 0].dropna(subset=["clv_low", "vr", "x1", "z0"]).copy()
    dn["prod"] = dn["clv_low"] * dn["vr"]
    dn["q_prod"] = pd.qcut(dn["prod"], 5, labels=False)
    dn["q_z"] = pd.qcut(dn["z0"], 3, labels=False)  # 0 = largest scaled fall
    res["down: product quintile x fall-size tercile (0=biggest fall)"] = table(dn, ["q_z", "q_prod"])
    dn["q_vr"] = pd.qcut(dn["vr"], 5, labels=False)
    res["down: volume quintile x fall-size tercile"] = table(dn, ["q_z", "q_vr"])
    dn["d_prod"] = pd.qcut(dn["prod"], 20, labels=False)
    res["down: product top ventiles"] = table(dn[dn["d_prod"] >= 14], "d_prod")
    res["down top-fifth product: 2-day excess (grid2)"] = table(dn[(dn["pos"] % 2 == 0)], "q_prod", "x2")
    # does the forecast actually separate? book positions by forecast bucket
    act = d[(d["fc"] > 0)].dropna(subset=["x1"]).copy()
    act["q_fc"] = pd.qcut(act["fc"], 5, labels=False, duplicates="drop")
    res["active: next-day excess by forecast quintile"] = table(act, "q_fc")
    res["active: mean alloc by forecast quintile"] = act.groupby("q_fc")["alloc"].mean()
    # all days: wide range scaled, by fall
    allb = d.dropna(subset=["z0", "x1", "wr"]).copy()
    allb["q_z"] = pd.qcut(allb["z0"], 10, labels=False)
    res["all: biggest-fall decile by window half"] = table(allb[allb["q_z"] == 0], allb.loc[allb["q_z"] == 0, "win"].str[1:].astype(int) > 9)
    res["down top-fifth product by window group"] = table(dn[dn["q_prod"] == 4], dn.loc[dn["q_prod"] == 4, "win"].str[1:].astype(int) // 5)
    res["down top-fifth product by coin"] = table(dn[dn["q_prod"] == 4], "coin")
    return res
