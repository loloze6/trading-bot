def explore(data):
    import numpy as np, pandas as pd
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        allg = []
        frames = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            o, h, l, c, v = b["open"], b["high"], b["low"], b["close"], b["volume"]
            rng = (h - l).replace(0, np.nan)
            f = pd.DataFrame(index=b.index)
            f["coin"] = coin
            f["win"] = w
            f["fwd"] = c.shift(-H) / c - 1
            f["fwd1"] = c.shift(-1) / c - 1
            f["fwd7"] = c.shift(-7) / c - 1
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
            f["vol20_rel"] = vol20 / vol20.rolling(90, min_periods=30).mean()
            ts = pd.to_datetime(b["timestamp"])
            f["wd"] = ts.dt.weekday.values
            f["yr"] = ts.dt.year.values
            f["ra"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            f["grid"] = (np.arange(len(b)) % H) == 0
            f["day"] = ts.dt.floor("D").astype("int64").values
            frames.append(f)
            allg.append(f.loc[f["grid"], ["fwd"]])
        drift = pd.concat(allg)["fwd"].mean()
        df = pd.concat(frames, ignore_index=True)
        df["ex"] = df["fwd"] - drift
        rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    G = D[D["ra"] & D["grid"]].dropna(subset=["ex"])
    out = {"n_grid_ra": len(G), "days_ra": G["day"].nunique(),
           "mean_ex_all_ra%": round(G["ex"].mean() * 100, 3),
           "mean_fwd_all_ra%": round(G["fwd"].mean() * 100, 3)}

    def slope_t(s, col):
        z = (s[col] - s[col].mean()) / s[col].std()
        y = s["ex"] - s["ex"].mean()
        den = (z ** 2).sum()
        beta = (z * y).sum() / den
        e = y - beta * z
        sc = (z * e).groupby(s["day"]).sum()
        se = np.sqrt((sc ** 2).sum()) / den
        return beta / se

    summ = []
    for col in ["lw_share", "lw_vol", "up_share", "clv", "ret1_z", "ret5_z", "ret20_z",
                "range_rel", "dist_hi20", "vol_rel", "vol20_rel"]:
        s = G.dropna(subset=[col])
        lab = pd.qcut(s[col].rank(method="first"), 3, labels=False)
        g = s.groupby(lab)["ex"]
        m = g.mean() * 100
        tt = g.apply(lambda x: x.mean() / (x.std(ddof=1) / np.sqrt(len(x))))
        summ.append({"var": col, "n": len(s), "low%": m[0], "mid%": m[1], "high%": m[2],
                     "t_low": tt[0], "t_high": tt[2], "slope_t": slope_t(s, col)})
    out["tercile_summary"] = pd.DataFrame(summ).set_index("var").round(3)

    # quintiles of the most interesting ones
    for col in ["ret20_z", "dist_hi20", "lw_vol"]:
        s = G.dropna(subset=[col])
        lab = pd.qcut(s[col].rank(method="first"), 5, labels=False)
        g = s.groupby(lab)
        out["q5_" + col] = pd.DataFrame({"mid": g[col].median(), "n": g.size(),
                                         "ex%": g["ex"].mean() * 100,
                                         "t": g["ex"].apply(lambda x: x.mean() / (x.std(ddof=1) / np.sqrt(len(x))))}).round(3)

    g = G.groupby("wd")["ex"]
    out["weekday"] = pd.DataFrame({"n": g.size(), "ex%": g.mean() * 100,
                                   "t": g.apply(lambda x: x.mean() / (x.std(ddof=1) / np.sqrt(len(x))))}).round(3)
    g = G.groupby("coin")["ex"]
    out["coin"] = pd.DataFrame({"n": g.size(), "ex%": g.mean() * 100}).round(3)
    g = G.groupby("yr")["ex"]
    out["year"] = pd.DataFrame({"n": g.size(), "ex%": g.mean() * 100}).round(3)

    # book on regime days
    br = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w]
            ra = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).values
            dd = d.copy().reset_index(drop=True)
            dd["ra_prev"] = pd.Series(ra[:len(dd)]).shift(1).values if len(ra) >= len(dd) else np.nan
            dd["coin"] = coin; dd["win"] = w
            br.append(dd)
    B = pd.concat(br, ignore_index=True)
    R = B[B["ra_prev"] == True].dropna(subset=["book_return", "coin_return"])
    out["book_ra"] = pd.Series({"n": len(R), "book_mean_bps": R["book_return"].mean() * 1e4,
                                "coin_mean_bps": R["coin_return"].mean() * 1e4,
                                "corr": R["book_return"].corr(R["coin_return"]),
                                "beta": np.cov(R["book_return"], R["coin_return"])[0, 1] / R["coin_return"].var()}).round(3)
    return out
