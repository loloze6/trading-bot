def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            closes = [b["close"].astype(float)]
            for k in range(1, 12):
                c = f"other_close_{k}"
                if c in b.columns:
                    closes.append(pd.to_numeric(b[c], errors="coerce"))
            C = pd.concat(closes, axis=1)
            L = np.log(C)
            r3 = L - L.shift(3)
            r1 = L - L.shift(1)
            mkt = r3.mean(axis=1, skipna=True)
            mkt1 = r1.mean(axis=1, skipna=True)
            n = r3.notna().sum(axis=1)
            breadth = ((r3 > 0).sum(axis=1) - (r3 < 0).sum(axis=1)) / n.replace(0, np.nan)
            mktabs = mkt.abs().rolling(60, min_periods=20).mean()
            mkt1sd = mkt1.rolling(60, min_periods=20).std()
            own1 = r1.iloc[:, 0]
            ownsd = own1.rolling(60, min_periods=20).std()
            close = b["close"].astype(float)
            d = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "mkt3": mkt, "mktz": mkt / mktabs, "breadth": breadth, "n": n,
                "mkt1z": mkt1 / mkt1sd, "own1z": own1 / ownsd,
                "own3z": r3.iloc[:, 0] / (np.sqrt(3) * ownsd),
                "f1": close.shift(-1) / close - 1, "f3": close.shift(-3) / close - 1,
                "f5": close.shift(-5) / close - 1, "f10": close.shift(-10) / close - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "fc": b["forecast"],
            })
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = A["ts"].dt.floor("D")
    A["year"] = A["ts"].dt.year
    A = A[A["n"] >= 4]

    def daytstat(x, y):
        dd = pd.DataFrame({"d": x, "y": y}).dropna()
        if len(dd) < 5:
            return np.nan, np.nan, len(dd), 0
        m = dd["y"].mean()
        s = (dd["y"] - m).groupby(dd["d"]).sum()
        se = np.sqrt((s ** 2).sum()) / len(dd)
        return m, (m / se if se > 0 else np.nan), len(dd), dd["d"].nunique()

    def grid(h):
        G = A[(A["pos"] % h == 0)].copy()
        f = f"f{h}"
        G = G[G[f].notna()]
        G["x"] = G[f] - G.groupby("coin")[f].transform("mean")
        return G

    out = {}
    # market z deciles, h = 1,3,5,10
    for h in [3, 5, 10]:
        G = grid(h).dropna(subset=["mktz"])
        G["q"] = pd.qcut(G["mktz"], 10, labels=False, duplicates="drop")
        res = []
        for g, s in G.groupby("q"):
            m, t, nn, nd = daytstat(s["day"], s["x"])
            res.append({"dec": g, "mid_z": s["mktz"].median(), "mean_x": m, "t": t, "n": nn, "days": nd})
        out[f"mktz deciles, h{h}"] = pd.DataFrame(res)
    # top decile stability for h3: by year and by agitation/trend
    G = grid(3).dropna(subset=["mktz"])
    cut = G["mktz"].quantile(0.9)
    T = G[G["mktz"] >= cut]
    res = []
    for y, s in T.groupby("year"):
        m, t, nn, nd = daytstat(s["day"], s["x"])
        res.append({"year": y, "mean_x": m, "t": t, "n": nn, "days": nd})
    out["top mktz decile h3 by year"] = pd.DataFrame(res)
    res = []
    for (tr, ag), s in T.groupby(["trend", "agit"]):
        m, t, nn, nd = daytstat(s["day"], s["x"])
        res.append({"trend": tr, "agit": ag, "mean_x": m, "t": t, "n": nn, "days": nd})
    out["top mktz decile h3 by regime"] = pd.DataFrame(res)
    # own one-day z deciles, h1 and h3
    for h in [1, 3]:
        G = grid(h).dropna(subset=["own1z"])
        G["q"] = pd.qcut(G["own1z"], 10, labels=False, duplicates="drop")
        res = []
        for g, s in G.groupby("q"):
            m, t, nn, nd = daytstat(s["day"], s["x"])
            res.append({"dec": g, "mid_z": s["own1z"].median(), "mean_x": m, "t": t, "n": nn, "days": nd})
        out[f"own1z deciles, h{h}"] = pd.DataFrame(res)
    # spearman of mktz vs x by agitation, h3 and h5
    res = []
    for h in [3, 5]:
        G = grid(h).dropna(subset=["mktz"])
        for ag, s in G.groupby("agit"):
            c = stats.spearmanr(s["mktz"], s["x"])
            res.append({"h": h, "agit": ag, "rho": c.correlation, "p": c.pvalue, "n": len(s)})
        for tr, s in G.groupby("trend"):
            c = stats.spearmanr(s["mktz"], s["x"])
            res.append({"h": h, "trend": tr, "rho": c.correlation, "p": c.pvalue, "n": len(s)})
    out["mktz rank corr by regime"] = pd.DataFrame(res)
    # book: days around largest book gains/losses
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(x.assign(coin=coin, w=w))
    Dy = pd.concat(dd)
    Dy["br"] = pd.to_numeric(Dy["book_return"], errors="coerce")
    Bk = Dy.groupby("day")["br"].mean().dropna()
    out["book daily: skew, top1% share of total"] = pd.Series({
        "skew": stats.skew(Bk), "n_days": len(Bk),
        "share of sum from top 1% days": Bk[Bk >= Bk.quantile(0.99)].sum() / Bk.sum(),
        "share of sum from bottom 1% days": Bk[Bk <= Bk.quantile(0.01)].sum() / Bk.sum()})
    return out
