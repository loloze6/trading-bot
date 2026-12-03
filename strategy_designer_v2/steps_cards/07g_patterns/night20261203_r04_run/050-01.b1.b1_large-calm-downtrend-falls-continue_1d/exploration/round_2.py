def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 5
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        r_all = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                r_all.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(r_all) if r_all else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            r1 = c.pct_change()
            sd30 = r1.rolling(30).std()
            sd10 = r1.rolling(10).std()
            b["z7"] = (c / c.shift(7) - 1) / (sd30 * np.sqrt(7))
            b["z3"] = (c / c.shift(3) - 1) / (sd30 * np.sqrt(3))
            b["z1"] = r1 / sd30
            b["z14"] = (c / c.shift(14) - 1) / (sd30 * np.sqrt(14))
            b["z28"] = (c / c.shift(28) - 1) / (sd30 * np.sqrt(28))
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["clv"] = (b["close"] - b["low"]) / rng
            b["wide"] = (rng / c) / sd30
            hi20 = b["high"].rolling(20).max(); lo20 = b["low"].rolling(20).min()
            b["pos20"] = (c - lo20) / (hi20 - lo20)
            b["volratio"] = sd10 / sd30
            b["dd20"] = (c / hi20 - 1) / (sd30 * np.sqrt(20))
            b["fwd"] = c.shift(-H) / c - 1
            b["xsr"] = -(b["fwd"] - drift[coin])
            b["fwd1"] = c.shift(-1) / c - 1
            b["isgrid"] = (np.arange(len(b)) % H == 0)
            b["coin"] = coin; b["win"] = w
            ts = pd.to_datetime(b["timestamp"])
            b["wd"] = ts.dt.weekday
            b["yr"] = ts.dt.year
            b["dkey"] = ts.dt.floor("D")
            b["isfc"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    g = df[df["isgrid"] & df["isfc"] & df["fwd"].notna()].copy()
    def ct(s):
        dd = s.groupby(g.loc[s.index, "dkey"]).sum()
        n = len(s); G = len(dd)
        if G < 3: return np.nan
        m = s.mean()
        resid = (s - m).groupby(g.loc[s.index, "dkey"]).sum()
        se = np.sqrt((resid ** 2).sum() * G / (G - 1)) / n
        return m / se
    out = {"n_grid_fc": int(len(g)), "share_fc_bars": float(df["isfc"].mean()),
           "fc_mean_xs": float(g["xsr"].mean()), "fc_t_clu": float(ct(g["xsr"]))}
    def q(col, k=5):
        s = g.dropna(subset=[col])
        lab = pd.qcut(s[col], k, duplicates="drop")
        r = s.groupby(lab, observed=True)["xsr"].agg(["count", "mean"])
        r["t_clu"] = [ct(s.loc[lab == L, "xsr"]) for L in r.index]
        r["rho"] = stats.spearmanr(s[col], s["xsr"]).correlation
        return r.round(4)
    for col in ["z7", "z3", "z1", "z14", "z28", "clv", "wide", "pos20", "volratio", "dd20"]:
        out["q_" + col] = q(col)
    out["weekday"] = g.groupby("wd")["xsr"].agg(["count", "mean"]).round(4)
    out["year"] = g.groupby("yr")["xsr"].agg(["count", "mean"]).round(4)
    out["coin"] = g.groupby("coin")["xsr"].agg(["count", "mean"]).round(4)
    d = df[df["isfc"] & df["fwd1"].notna()].copy()
    d["posn"] = d["postRebalance_current_allocation"]
    d["pnl"] = d["posn"] * d["fwd1"]
    ip = d[d["posn"] != 0]
    out["book_inpos_share"] = float((d["posn"] != 0).mean())
    out["book_pnl_by_z7q"] = ip.groupby(pd.qcut(ip["z7"], 4), observed=True)["pnl"].agg(["count", "mean"]).round(5)
    out["book_pnl_by_volratio"] = ip.groupby(pd.qcut(ip["volratio"], 4), observed=True)["pnl"].agg(["count", "mean"]).round(5)
    return out
