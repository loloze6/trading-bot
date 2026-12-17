def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r24 = c / c.shift(24) - 1
            swing = r24.abs().rolling(720, min_periods=360).mean()
            z = r24 / swing
            vr = v.rolling(24).mean() / v.shift(24).rolling(720, min_periods=360).mean()
            r1 = c / c.shift(1) - 1
            vol30 = r1.rolling(720, min_periods=360).std()
            vol1y = vol30.rolling(2160, min_periods=500).median()
            fwd = c.shift(-48) / c - 1
            # 24h-share of max hourly volume (concentration)
            conc = v.rolling(24).max() / v.rolling(24).sum()
            ts = pd.to_datetime(b["timestamp"], utc=True)
            df = pd.DataFrame({"coin": coin, "w": w, "z": z, "vr": vr, "fwd": fwd, "conc": conc,
                               "r24": r24, "vrel": vol30 / vol1y,
                               "reg": b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str),
                               "fc": b["forecast"].astype(float), "hour": ts.dt.hour, "wd": ts.dt.weekday,
                               "day": ts.dt.floor("D")})
            df = df.iloc[::48]
            rows.append(df)
    g = pd.concat(rows).dropna(subset=["fwd"])
    hold = g.groupby("coin")["fwd"].mean()
    g["ex"] = g["fwd"] - g["coin"].map(hold)

    def ct(s):
        s = s.dropna()
        if len(s) < 5: return pd.Series({"n": len(s), "mean%": np.nan, "t_day": np.nan})
        d = (s["ex"] - s["ex"].mean()).groupby(s["day"]).sum()
        G = len(d); se = np.sqrt((d**2).sum() * G / (G - 1)) / len(s)
        return pd.Series({"n": len(s), "days": G, "mean%": 100 * s["ex"].mean(), "t_day": s["ex"].mean() / se})
    def tab(df, key):
        return df.groupby(key)[["ex", "day"]].apply(ct)

    g["zb"] = pd.cut(g["z"], [-99, -2, -1, -0.3, 0.3, 1, 2, 99])
    g["vrb"] = pd.qcut(g["vr"], 4)
    out = {}
    out["reg_all"] = tab(g, "reg")
    out["zbin_all"] = tab(g, "zb")
    out["reg_x_zbin_falls"] = tab(g[g.z < -1], "reg")
    out["reg_x_zbin_rises"] = tab(g[g.z > 1], "reg")
    fa = g[g.reg == "falling agitated"]
    out["FA_zbin"] = tab(fa, "zb")
    out["FA_vr_quart_falls"] = tab(fa[fa.z < 0], pd.qcut(fa[fa.z < 0]["vr"], 4))
    out["FA_conc_quart_falls"] = tab(fa[fa.z < 0], pd.qcut(fa[fa.z < 0]["conc"], 4))
    out["FA_fc_pos_quart"] = tab(fa[fa.fc > 0], pd.qcut(fa[fa.fc > 0]["fc"], 4, duplicates="drop"))
    out["falls_vr_quart_all_regimes"] = tab(g[g.z < -1], pd.qcut(g[g.z < -1]["vr"], 4))
    out["rises_vr_quart_all"] = tab(g[g.z > 1], pd.qcut(g[g.z > 1]["vr"], 4))
    out["hour_all"] = tab(g, "hour")
    out["wd_all"] = tab(g, "wd")
    out["year_FA_falls"] = tab(fa[fa.z < 0], fa[fa.z < 0]["day"].dt.year)
    # book on days
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["w"] = w; dd.append(d)
    D = pd.concat(dd).dropna(subset=["book_return"])
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["book_wd"] = D.groupby("wd")["book_return"].agg(["count", "mean", "std"])
    nz = D[D.book_return != 0]
    out["book_window"] = nz.groupby("w")["book_return"].agg(["count", "mean"]).assign(coin_mean=nz.groupby("w")["coin_return"].mean())
    return out
