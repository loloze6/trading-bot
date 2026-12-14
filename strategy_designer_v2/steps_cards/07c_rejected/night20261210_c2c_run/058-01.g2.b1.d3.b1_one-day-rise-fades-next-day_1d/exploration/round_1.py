def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "reg": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                               "z1": r1 / sd30,
                               "z3": (c / c.shift(3) - 1) / (sd30 * np.sqrt(3)),
                               "z5": (c / c.shift(5) - 1) / (sd30 * np.sqrt(5))})
            for h in [1, 2, 3, 5, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    drift = {h: d[d.pos % h == 0].groupby("coin")[f"f{h}"].mean() for h in [1, 2, 3, 5, 10]}

    def ct(x, days):
        s = pd.Series(x.values, index=days.values).groupby(level=0).sum()
        n = len(s)
        m = x.mean()
        dev = pd.Series((x - m).values, index=days.values).groupby(level=0).sum()
        se = np.sqrt((dev ** 2).sum()) / len(x)
        return m, (m / se if se > 0 else np.nan), n

    summ = []
    for zname in ["z1", "z3", "z5"]:
        for h in [1, 2, 3, 5, 10]:
            g = d[(d.pos % h == 0) & d.reg & (d[zname] > 0)].dropna(subset=[f"f{h}", zname]).copy()
            g["ex"] = -(g[f"f{h}"] - g.coin.map(drift[h]))
            g["tot"] = -g[f"f{h}"]
            m, t, n = ct(g["ex"], g["day"])
            rho = stats.spearmanr(g[zname], g["ex"])[0] if len(g) > 5 else np.nan
            top = g[g[zname] > g[zname].quantile(0.67)]
            mt, tt, nt = ct(top["ex"], top["day"]) if len(top) > 5 else (np.nan, np.nan, 0)
            summ.append([zname, h, len(g), n, m * 100, t, rho, g["tot"].mean() * 100, mt * 100, tt, len(top)])
    out["short_excess_by_rise_horizon"] = pd.DataFrame(summ, columns=["rise", "h", "cases", "days", "ex%", "t", "rho", "tot%", "top3rd_ex%", "top_t", "top_n"]).round(3)
    # z1 quintiles at h=1 and h=3 in regime, also falls (z<0) for comparison
    for h in [1, 3]:
        g = d[(d.pos % h == 0) & d.reg].dropna(subset=[f"f{h}", "z1"]).copy()
        g["ex"] = -(g[f"f{h}"] - g.coin.map(drift[h]))
        g["bin"] = pd.cut(g["z1"], [-np.inf, -2, -1, 0, 0.5, 1, 2, np.inf])
        out[f"z1_bins_h{h}_shortex%"] = g.groupby("bin", observed=True)["ex"].agg(["count", "mean", "std"]).assign(mean=lambda x: x["mean"] * 100, std=lambda x: x["std"] * 100).round(3)
    g = d[d.reg & (d.z3 > 0) & (d.pos % 3 == 0)].dropna(subset=["f3"]).copy()
    g["ex"] = -(g["f3"] - g.coin.map(drift[3]))
    out["z3_h3_by_coin"] = g.groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    out["z3_h3_by_year"] = g.groupby("year")["ex"].agg(["count", "mean"]).round(4)
    g = d[d.reg & (d.z1 > 0)].dropna(subset=["f1"]).copy()
    g["ex"] = -(g["f1"] - g.coin.map(drift[1]))
    out["z1_h1_by_coin"] = g.groupby("coin")["ex"].agg(["count", "mean"]).round(4)
    out["z1_h1_by_year"] = g.groupby("year")["ex"].agg(["count", "mean"]).round(4)
    out["regime_bars"] = int(d.reg.sum())
    return out
