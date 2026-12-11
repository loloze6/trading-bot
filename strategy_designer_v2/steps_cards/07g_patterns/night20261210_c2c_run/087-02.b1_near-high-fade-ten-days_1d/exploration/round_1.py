def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            hi30 = c.rolling(30, min_periods=20).max()
            lo30 = c.rolling(30, min_periods=20).min()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "gap": (c / hi30 - 1) / sd30,
                "lowgap": (c / lo30 - 1) / sd30,
                "r1z": r1 / sd30,
                "r5z": (c / c.shift(5) - 1) / (sd30 * np.sqrt(5)),
                "r20z": (c / c.shift(20) - 1) / (sd30 * np.sqrt(20)),
                "volratio": sd30 / r1.rolling(90, min_periods=60).std(),
                "range": ((b["high"] - b["low"]) / c) / sd30,
                "clpos": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "volz": np.log(b["volume"].replace(0, np.nan)) - np.log(b["volume"].replace(0, np.nan)).rolling(30, min_periods=20).mean(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "f3": c.shift(-3) / c - 1, "f5": c.shift(-5) / c - 1, "f10": c.shift(-10) / c - 1,
                "alloc": b["postRebalance_current_allocation"],
            })
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin over all windows (nonoverlapping)
    drift = {}
    for h in (3, 5, 10):
        g = A[A.pos % h == 0]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    out["regime share"] = A.groupby(["coin"])["fa"].mean()
    F = A[A.fa]
    res = []
    for h in (3, 5, 10):
        G = F[F.pos % h == 0].copy()
        G["u"] = G[f"f{h}"] - G.coin.map(drift[h])
        G = G.dropna(subset=["u"])
        for feat in ["gap", "lowgap", "r1z", "r5z", "r20z", "volratio", "range", "clpos", "volz"]:
            H = G.dropna(subset=[feat])
            if len(H) < 20: continue
            rho, p = stats.spearmanr(H[feat], H["u"])
            q = H[feat].quantile([0.33, 0.67]).values
            lo = H[H[feat] <= q[0]]["u"].mean(); hi = H[H[feat] >= q[1]]["u"].mean()
            res.append(dict(h=h, feat=feat, n=len(H), rho=round(rho, 3), p=round(p, 4),
                            low_third=round(lo, 4), high_third=round(hi, 4)))
        res.append(dict(h=h, feat="ALL", n=len(G), rho=np.nan, p=np.nan,
                        low_third=round(G["u"].mean(), 4),
                        high_third=round(G["u"].mean() / (G["u"].std() / np.sqrt(len(G))), 3)))
    out["features vs unusual fwd (falling agitated)"] = pd.DataFrame(res)
    G = F[F.pos % 5 == 0].copy(); G["u"] = G.f5 - G.coin.map(drift[5])
    out["wd 5d"] = G.groupby("wd")["u"].agg(["count", "mean"])
    out["coin 10d"] = F[F.pos % 10 == 0].assign(u=lambda x: x.f10 - x.coin.map(drift[10])).groupby("coin")["u"].agg(["count", "mean"])
    out["win 10d"] = F[F.pos % 10 == 0].assign(u=lambda x: x.f10 - x.coin.map(drift[10])).groupby("win")["u"].agg(["count", "mean"])
    return out
