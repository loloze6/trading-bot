def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, ws in data["bars"].items():
        allr = []
        for w, b in ws.items():
            c = b["close"].astype(float).values
            allr.append(pd.Series(c).pct_change().dropna())
        mu = pd.concat(allr).mean()
        sd1 = pd.concat(allr).std()
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({"coin": coin, "w": w, "day": ts.dt.floor("D"), "r": r,
                              "n1": c.shift(-1) / c - 1 - mu,
                              "n3": c.shift(-3) / c - 1 - 3 * mu,
                              "pos": np.arange(len(b)),
                              "vol": r.rolling(30, min_periods=20).std(),
                              "vlong": r.rolling(365, min_periods=120).std(),
                              "tr": b["regime_trend"], "ag": b["regime_agitation"],
                              "wn": int(w[1:])})
            d["z"] = d["r"] / d["vol"]
            d["vrel"] = d["vol"] / d["vlong"]
            rows.append(d)
    D = pd.concat(rows).dropna(subset=["r", "z"])
    def tday(df, col):
        x = df.dropna(subset=[col])
        s = x.groupby("day")[col].sum()
        n = len(x); nd = len(s)
        if nd < 3: return pd.Series({"n": n, "days": nd, "mean%": np.nan, "t_day": np.nan})
        m = x[col].mean()
        dev = (x[col] - m).groupby(x["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series({"n": n, "days": nd, "mean%": 100 * m, "t_day": m / se})
    D["c1"] = -np.sign(D["r"]) * D["n1"]          # reversal gain 1 day
    D["c3"] = -np.sign(D["r"]) * D["n3"]
    D3 = D[D["pos"] % 3 == 0]
    out = {}
    D["vrq"] = pd.qcut(D["vrel"], 4, labels=False, duplicates="drop")
    out["1d reversal by vol/long-vol quartile"] = D.groupby("vrq").apply(lambda g: tday(g, "c1"))
    D["zq"] = pd.qcut(D["z"].abs(), 4, labels=False)
    hv = D[D["vrq"] == 3]
    out["1d reversal, top vrel, by |z| quartile"] = hv.groupby("zq").apply(lambda g: tday(g, "c1"))
    out["1d reversal, top vrel, by sign"] = hv.groupby(np.sign(hv["r"])).apply(lambda g: tday(g, "c1"))
    out["1d reversal by agitation x sign"] = D.groupby(["ag", np.sign(D["r"])]).apply(lambda g: tday(g, "c1"))
    out["1d reversal by trend x agitation"] = D.groupby(["tr", "ag"]).apply(lambda g: tday(g, "c1"))
    D3 = D3.assign(vrq=D.loc[D3.index if False else D3.index, "vrq"] if False else pd.qcut(D3["vrel"], 4, labels=False, duplicates="drop"))
    out["3d reversal (grid) by vrel quartile"] = D3.groupby("vrq").apply(lambda g: tday(g, "c3"))
    D["half"] = np.where(D["wn"] <= 12, "w1-w12", "w13-w18")
    out["1d reversal top vrel by window half"] = D[D["vrq"] == 3].groupby("half").apply(lambda g: tday(g, "c1"))
    out["1d reversal all by window half"] = D.groupby("half").apply(lambda g: tday(g, "c1"))
    # graded: regress reversal gain on |z|*vrel
    x = (D["z"].abs() * D["vrel"]); y = D["c1"]
    m = x.notna() & y.notna()
    out["corr(|z|*vrel, reversal gain)"] = float(np.corrcoef(x[m], y[m])[0, 1])
    out["n for corr"] = int(m.sum())
    # book's largest gains/losses days
    dd = []
    for coin, ws in data["days"].items():
        for w, t in ws.items():
            dd.append(t.assign(coin=coin))
    Dy = pd.concat(dd).dropna(subset=["book_return"])
    Dy["bq"] = pd.qcut(Dy["book_return"].rank(method="first"), 10, labels=False)
    out["coin return by book-return decile"] = Dy.groupby("bq").agg(n=("coin_return", "size"), book=("book_return", "mean"), coin=("coin_return", "mean"))
    return out
