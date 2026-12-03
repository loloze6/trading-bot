def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in (1, 2, 3, 5, 10)}
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].astype(float)
            for h in allr:
                idx = np.arange(0, len(c) - h, h)
                allr[h] += list(c.values[idx + h] / c.values[idx] - 1)
            r = c.pct_change()
            sd20 = r.rolling(20).std()
            f = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(c)),
                "trend": df["regime_trend"].values, "ag": df["regime_agitation"].values,
                "z1": r / sd20,
                "dayret": r,
                "z2": (c / c.shift(2) - 1) / (sd20 * np.sqrt(2)),
                "z3": (c / c.shift(3) - 1) / (sd20 * np.sqrt(3)),
                "rng": (df["high"] - df["low"]) / c / sd20,
                "dayclose": (c - df["low"]) / (df["high"] - df["low"]),
                "day": pd.to_datetime(df["timestamp"]).dt.floor("D"),
                "year": pd.to_datetime(df["timestamp"]).dt.year,
            })
            for h in allr:
                f[f"fwd{h}"] = c.shift(-h) / c - 1
            rows.append(f)
        for h in allr:
            drift[(coin, h)] = np.mean(allr[h])
    F = pd.concat(rows, ignore_index=True)
    F = F[(F.trend == "falling") & (F.ag == "calm")].copy()
    for h in (1, 2, 3, 5, 10):
        F[f"s{h}"] = -(F[f"fwd{h}"] - F.coin.map(lambda x: drift[(x, h)]))
    out = {}
    def tab(h, feat, q=5, G=None):
        if G is None:
            G = F[(F.pos % h == 0)]
        G = G.dropna(subset=[feat, f"s{h}"]).copy()
        G["q"] = pd.qcut(G[feat], q, labels=False, duplicates="drop")
        res = []
        for k, g in G.groupby("q"):
            d = g.groupby("day")[f"s{h}"].sum()
            t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan
            res.append({"q": k, "lo": g[feat].min(), "hi": g[feat].max(), "n": len(g),
                        "mean_short": g[f"s{h}"].mean(), "t_day": t})
        rho = stats.spearmanr(G[feat], G[f"s{h}"])
        df_ = pd.DataFrame(res)
        df_["rho"] = rho.correlation
        df_["p"] = rho.pvalue
        return df_
    for feat in ["z1", "z2", "z3"]:
        for h in (2, 3, 5):
            out[f"{feat}_h{h}"] = tab(h, feat, q=4)
    out["rng_h3"] = tab(3, "rng", q=4)
    # robustness of z1 at h5: by coin and by year halves, rho of graded negative-day only
    G = F[F.pos % 5 == 0].dropna(subset=["z1", "s5"])
    rc = []
    for coin, g in G.groupby("coin"):
        if len(g) > 8:
            rc.append({"coin": coin, "n": len(g), "rho": stats.spearmanr(g.z1, g.s5).correlation})
    out["z1_h5_by_coin"] = pd.DataFrame(rc)
    ry = []
    for y, g in G.groupby("year"):
        if len(g) > 8:
            ry.append({"year": y, "n": len(g), "rho": stats.spearmanr(g.z1, g.s5).correlation,
                       "mean_s5_down": g[g.z1 < 0].s5.mean(), "mean_s5_up": g[g.z1 >= 0].s5.mean()})
    out["z1_h5_by_year"] = pd.DataFrame(ry)
    # all 5 phase offsets of the grid, to check grid luck
    po = []
    for off in range(5):
        Gk = F[F.pos % 5 == off].dropna(subset=["z1", "s5"])
        po.append({"offset": off, "n": len(Gk), "rho": stats.spearmanr(Gk.z1, Gk.s5).correlation,
                   "p": stats.spearmanr(Gk.z1, Gk.s5).pvalue})
    out["z1_h5_offsets"] = pd.DataFrame(po)
    # book: largest gains/losses days, what preceded
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; dd.append(d)
    D = pd.concat(dd)
    D = D.dropna(subset=["book_return"])
    D = D[D.book_return != 0]
    D["prev_coin"] = D.groupby(["coin"])["coin_return"].shift(1)
    D["q"] = pd.qcut(D.book_return, 10, labels=False, duplicates="drop")
    out["book_deciles"] = D.groupby("q").agg(n=("book_return", "size"), book=("book_return", "mean"),
                                             coin=("coin_return", "mean"), prev_coin=("prev_coin", "mean"))
    return out
