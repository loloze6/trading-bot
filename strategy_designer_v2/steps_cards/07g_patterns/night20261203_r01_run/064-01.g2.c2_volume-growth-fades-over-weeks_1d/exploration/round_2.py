def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    drift = {}
    for coin, ws in bars.items():
        for h in (5, 10, 20):
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]; v = df["volume"]
            f = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(df))})
            f["day"] = pd.to_datetime(df["timestamp"]).dt.floor("D")
            f["yr"] = pd.to_datetime(df["timestamp"]).dt.year
            f["inreg"] = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            lr = np.log(c).diff()
            f["vol20"] = lr.rolling(20).std()
            f["vol60"] = lr.rolling(60).std()
            f["volrel"] = np.log(f["vol20"] / f["vol60"])
            f["vratio"] = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            f["vratio14"] = np.log(v.rolling(14).mean() / v.shift(14).rolling(14).mean())
            f["vratio7"] = np.log(v.rolling(7).mean() / v.shift(7).rolling(28).mean())
            f["r5"] = np.log(c / c.shift(5))
            for h in (5, 10, 20):
                fr = c.shift(-h) / c - 1
                f[f"t{h}"] = fr
                f[f"f{h}"] = fr - drift[(coin, h)]
                f[f"g{h}"] = (f["pos"] % h == 0)
            rows.append(f)
    A = pd.concat(rows)
    R = A[A.inreg]
    def clt(d, x, y):
        sl = stats.linregress(d[x], d[y])
        resid = d[y] - sl.intercept - sl.slope * d[x]
        xc = d[x] - d[x].mean()
        s = (xc * resid).groupby(d["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (xc ** 2).sum()
        return sl.slope, sl.slope / sl.stderr, sl.slope / se, len(d), d["day"].nunique()
    res = []
    for h in (5, 10, 20):
        G = R[R[f"g{h}"]]
        for ft in ["vratio", "vratio14", "vratio7", "vol20", "volrel"]:
            d = G[[ft, f"f{h}", "day"]].dropna()
            if len(d) > 20:
                res.append([h, ft] + list(clt(d, ft, f"f{h}")))
    out["slopes_clustered"] = pd.DataFrame(res, columns=["h", "feat", "slope", "t", "t_day", "n", "days"])
    for h in (5, 10):
        G = R[R[f"g{h}"]].dropna(subset=["vratio14", f"f{h}"])
        G = G.assign(q=pd.qcut(G["vratio14"], 5, labels=False))
        out[f"q_vratio14_h{h}"] = G.groupby("q").agg(excess=(f"f{h}", "mean"), total=(f"t{h}", "mean"), n=(f"f{h}", "count"))
        out[f"vratio14_by_coin_h{h}"] = G.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "rho": stats.spearmanr(x["vratio14"], x[f"f{h}"])[0] if len(x) > 5 else np.nan}))
        out[f"vratio14_by_year_h{h}"] = G.groupby("yr").apply(lambda x: pd.Series({"n": len(x), "rho": stats.spearmanr(x["vratio14"], x[f"f{h}"])[0] if len(x) > 5 else np.nan}))
    for h in (10, 20):
        G = R[R[f"g{h}"]].dropna(subset=["vol20", f"f{h}"])
        G = G.assign(q=pd.qcut(G["vol20"], 4, labels=False))
        out[f"q_vol20_h{h}"] = G.groupby("q").agg(excess=(f"f{h}", "mean"), total=(f"t{h}", "mean"), n=(f"f{h}", "count"))
        out[f"vol20_by_coin_h{h}"] = G.groupby("coin").apply(lambda x: pd.Series({"n": len(x), "rho": stats.spearmanr(x["vol20"], x[f"f{h}"])[0] if len(x) > 5 else np.nan}))
    return out
