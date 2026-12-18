def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    H = 5
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20, min_periods=20).std()
            z = r1 / sd20
            r5past = c / c.shift(5) - 1
            sd5 = r1.rolling(60, min_periods=40).std() * np.sqrt(5)
            fwd = c.shift(-H) / c - 1
            fwd1 = c.shift(-1) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            rng = (b["high"] - b["low"]) / c
            clpos = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            vol = b["volume"].astype(float)
            vrel = vol / vol.rolling(20, min_periods=20).mean().shift(1)
            vol60 = r1.rolling(60, min_periods=40).std()
            vrank = vol60.rolling(250, min_periods=120).rank(pct=True)
            idx = np.arange(len(b))
            grid = (idx % H) == 0
            d = pd.DataFrame({"coin": coin, "w": w, "z": z, "fwd": fwd, "fwd1": fwd1,
                              "r5z": r5past / sd5, "grid": grid, "trend": b["regime_trend"],
                              "agit": b["regime_agitation"], "wd": ts.dt.weekday,
                              "rng": rng, "clpos": clpos, "vrel": vrel, "vrank": vrank,
                              "day": ts.dt.floor("D"), "pos": b["postRebalance_current_allocation"]})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = D[D.grid].groupby("coin")["fwd"].mean()
    D["ufwd"] = D["fwd"] - D["coin"].map(drift)
    G = D[D.grid].dropna(subset=["ufwd"])
    def summ(g, col="ufwd"):
        x = g[col]
        dd = g.groupby("day")[col].sum()
        t = dd.mean() / (dd.std() / np.sqrt(len(dd))) * 1.0 if len(dd) > 2 else np.nan
        return pd.Series({"n": len(x), "mean%": x.mean() * 100, "t_day": t})
    out = {}
    G = G.copy()
    G["zbin"] = pd.cut(G["z"], [-99, -2, -1, -0.3, 0.3, 1, 2, 99])
    out["by_z_1d"] = G.groupby("zbin").apply(summ)
    G["r5bin"] = pd.cut(G["r5z"], [-99, -2, -1, 0, 1, 2, 99])
    out["by_5d_scaled"] = G.groupby("r5bin").apply(summ)
    G["reg"] = G["trend"].astype(str) + "_" + G["agit"].astype(str)
    out["by_regime"] = G.groupby("reg").apply(summ)
    G["zs"] = np.sign(G["z"]).fillna(0)
    out["regime_x_zbig"] = G[G["z"].abs() > 1].groupby(["reg", "zs"]).apply(summ)
    out["by_weekday"] = G.groupby("wd").apply(summ)
    G["vb"] = pd.cut(G["vrank"], [0, 0.33, 0.66, 1.0])
    out["by_volrank"] = G.groupby("vb").apply(summ)
    G["vrb"] = pd.qcut(G["vrel"], 5, duplicates="drop")
    out["by_relvolume"] = G.groupby("vrb").apply(summ)
    G["cp"] = pd.cut(G["clpos"], [0, 0.2, 0.4, 0.6, 0.8, 1.0], include_lowest=True)
    out["by_closepos"] = G.groupby("cp").apply(summ)
    out["by_window"] = G.groupby("w").apply(summ)
    # book
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(x.assign(coin=coin, w=w))
    Dy = pd.concat(dd, ignore_index=True)
    bk = Dy.groupby("day")[["book_return", "coin_return"]].mean().dropna()
    out["book_mean_bps"] = pd.Series({"book": bk.book_return.mean() * 1e4, "hold": bk.coin_return.mean() * 1e4,
                                      "book_sharpe": bk.book_return.mean() / bk.book_return.std() * np.sqrt(365),
                                      "hold_sharpe": bk.coin_return.mean() / bk.coin_return.std() * np.sqrt(365), "days": len(bk)})
    return out
