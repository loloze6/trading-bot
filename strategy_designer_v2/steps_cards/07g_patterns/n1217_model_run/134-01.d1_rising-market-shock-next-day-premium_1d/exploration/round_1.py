def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            s = r.rolling(20).std(ddof=1)
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"]),
                "r": r, "z": r / s,
                "r20": c / c.shift(20) - 1,
                "n1": c.shift(-1) / c - 1,
                "n3": c.shift(-3) / c - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "pos": b["postRebalance_current_allocation"],
                "pos_index": np.arange(len(b)),
            })
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    df["day"] = df["ts"].dt.normalize()
    df["wd"] = df["ts"].dt.weekday
    mu = df.groupby("coin")["n1"].mean()
    df["x1"] = df["n1"] - df["coin"].map(mu)
    mu3 = df[df.pos_index % 3 == 0].groupby("coin")["n3"].mean()
    df["x3"] = df["n3"] - df["coin"].map(mu3)
    df = df.dropna(subset=["z", "x1"])

    def summ(g, col="x1"):
        g = g.dropna(subset=[col])
        ps = g.groupby("day")[col].sum()
        n = len(ps)
        t = ps.mean() / (ps.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan
        return pd.Series({"mean%": 100 * g[col].mean(), "cases": len(g), "days": n, "t_day": t})

    df["zb"] = pd.cut(df["z"], [-np.inf, -2, -1, -0.5, 0, 0.5, 1, 2, np.inf])
    out = {}
    out["by_zbin_all"] = df.groupby("zb", observed=True).apply(summ)
    for tr in ["rising", "falling", "choppy"]:
        out[f"by_zbin_{tr}"] = df[df.trend == tr].groupby("zb", observed=True).apply(summ)
    df["az"] = pd.cut(df["z"].abs(), [0, 1, 1.5, 2, 3, np.inf])
    out["abs_z_by_trend_agit"] = df[df.z.abs() >= 1].groupby(["trend", "agit"]).apply(summ)
    out["by_weekday_all"] = df.groupby("wd").apply(summ)
    out["by_weekday_rising"] = df[df.trend == "rising"].groupby("wd").apply(summ)
    g3 = df[df.pos_index % 3 == 0]
    out["x3_zbin_all"] = g3.groupby("zb", observed=True).apply(lambda g: summ(g, "x3"))
    df["r20b"] = pd.qcut(df["r20"], 5)
    out["r20_quint_x1"] = df.dropna(subset=["r20"]).groupby("r20b", observed=True).apply(summ)
    # slope tests of x1 on z within sign
    res = {}
    for nm, g in [("up_shock", df[df.z >= 1]), ("down_shock", df[df.z <= -1])]:
        sl = stats.linregress(g["z"].abs(), g["x1"])
        res[nm] = pd.Series({"slope_bps": sl.slope * 1e4, "t": sl.slope / sl.stderr, "n": len(g)})
    out["slopes_absz"] = pd.DataFrame(res).T
    out["by_year_absz_ge1"] = df[df.z.abs() >= 1].groupby(df["ts"].dt.year).apply(summ)
    return out
