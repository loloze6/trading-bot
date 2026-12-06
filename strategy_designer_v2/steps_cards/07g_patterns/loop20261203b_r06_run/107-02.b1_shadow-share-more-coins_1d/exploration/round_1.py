def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        allg = []
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            o, h, l, c, v = b["open"], b["high"], b["low"], b["close"], b["volume"]
            rng = (h - l).replace(0, np.nan)
            f = pd.DataFrame({"coin": coin, "win": w})
            f["fwd"] = c.shift(-H) / c - 1
            f["fwd1"] = c.shift(-1) / c - 1
            f["lw_share"] = (np.minimum(o, c) - l) / rng
            f["up_share"] = (h - np.maximum(o, c)) / rng
            f["clv"] = (c - l) / rng
            f["ret1"] = c / c.shift(1) - 1
            f["ret5"] = c / c.shift(5) - 1
            f["ret20"] = c / c.shift(20) - 1
            vol20 = f["ret1"].rolling(20, min_periods=10).std()
            f["ret1_z"] = f["ret1"] / vol20
            f["ret5_z"] = f["ret5"] / (vol20 * np.sqrt(5))
            f["ret20_z"] = f["ret20"] / (vol20 * np.sqrt(20))
            f["lw_vol"] = ((np.minimum(o, c) - l) / c) / vol20
            f["range_rel"] = (rng / c) / (rng / c).rolling(20, min_periods=10).mean()
            f["dist_hi20"] = c / h.rolling(20, min_periods=10).max() - 1
            f["vol_rel"] = v / v.rolling(20, min_periods=10).mean()
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            f["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            f["grid"] = (np.arange(len(b)) % H) == 0
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            frames.append(f)
            allg.append(f.loc[f["grid"], "fwd"])
        drift = pd.concat(allg).mean()
        df = pd.concat(frames)
        df["ex"] = df["fwd"] - drift
        df["ex1"] = df["fwd1"] - df["fwd1"].mean()
        rows.append(df)
    D = pd.concat(rows)
    G = D[D["ra"] & D["grid"]].dropna(subset=["ex"])
    out = {"n_grid_ra": len(G), "mean_ex_all_ra": round(G["ex"].mean() * 100, 3)}
    def tab(col, q=3):
        s = G.dropna(subset=[col])
        lab = pd.qcut(s[col].rank(method="first"), q, labels=False)
        g = s.groupby(lab)
        r = pd.DataFrame({"mid": g[col].median(), "n": g.size(),
                          "mean_ex%": g["ex"].mean() * 100,
                          "t": g["ex"].apply(lambda x: x.mean() / (x.std(ddof=1) / np.sqrt(len(x))))})
        # slope t day-clustered
        z = (s[col] - s[col].mean()) / s[col].std()
        prod = (z * (s["ex"] - s["ex"].mean()))
        num = prod.sum(); den = (z ** 2).sum()
        beta = num / den
        e = s["ex"] - s["ex"].mean() - beta * z
        sc = (z * e).groupby(s["day"]).sum()
        se = np.sqrt((sc ** 2).sum()) / den
        r["slope_t"] = beta / se
        return r.round(4)
    for col in ["lw_share", "lw_vol", "up_share", "clv", "ret1_z", "ret5_z", "ret20_z", "range_rel", "dist_hi20", "vol_rel"]:
        out[col] = tab(col)
    g = G.groupby("wd")["ex"]
    out["weekday"] = pd.DataFrame({"n": g.size(), "mean_ex%": g.mean() * 100,
                                   "t": g.apply(lambda x: x.mean() / (x.std(ddof=1) / np.sqrt(len(x))))}).round(3)
    g = G.groupby("coin")["ex"]
    out["coin"] = pd.DataFrame({"n": g.size(), "mean_ex%": g.mean() * 100}).round(3)
    return out
