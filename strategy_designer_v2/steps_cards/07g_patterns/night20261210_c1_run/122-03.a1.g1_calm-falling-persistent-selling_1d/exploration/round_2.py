def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    H = 10
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = pd.Series(df["close"].astype(float).values)
            n = len(c)
            d1 = c.diff()
            up = (d1 > 0).astype(float); up[d1.isna()] = np.nan
            upshare = up.rolling(20, min_periods=20).mean()
            ret60 = c.pct_change(60)
            ret20 = c.pct_change(20)
            ret5 = c.pct_change(5)
            vol20 = c.pct_change().rolling(20).std()
            hi60 = c.rolling(60).max()
            dhi = c / hi60 - 1
            tr = df["regime_trend"].values
            age = np.zeros(n)
            for i in range(n):
                age[i] = age[i-1] + 1 if i > 0 and tr[i] == tr[i-1] else 1
            for t in range(0, n - H, H):
                rows.append({"coin": coin, "win": w, "day": str(df["timestamp"].iloc[t])[:10],
                             "year": str(df["timestamp"].iloc[t])[:4],
                             "reg": f"{tr[t]} {df['regime_agitation'].iloc[t]}",
                             "downshare": 1 - upshare[t], "ret60": ret60[t], "ret20": ret20[t], "ret5": ret5[t],
                             "vol20": vol20[t], "dhi": dhi[t], "age": age[t],
                             "fwd": c[t + H] / c[t] - 1})
    d = pd.DataFrame(rows)
    d["ex"] = d["fwd"] - d.groupby("coin")["fwd"].transform("mean")

    def clus(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 15:
            return pd.Series({"n": len(g)})
        X = g[x] - g[x].mean()
        b = (X * g["ex"]).sum() / (X ** 2).sum()
        a = g["ex"].mean()
        e = g["ex"] - a - b * X
        s = (X * e).groupby(g["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / (X ** 2).sum()
        m = g["ex"].groupby(g["day"]).sum()
        tm = a / (np.sqrt((((g["ex"] - a).groupby(g["day"]).sum()) ** 2).sum()) / len(g))
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "slope": b, "t_cl": b / se, "mean_ex": a, "t_mean_cl": tm})
    for reg in ["falling calm", "falling agitated"]:
        g = d[d["reg"] == reg]
        out[reg + " graded"] = pd.DataFrame({x: clus(g, x) for x in ["downshare", "ret60", "ret20", "ret5", "vol20", "dhi", "age"]}).T
    fc = d[d["reg"] == "falling calm"]
    out["fc_by_win_ex"] = fc.groupby("win").agg(n=("ex", "size"), mean_ex=("ex", "mean")).T
    out["fc_by_coin"] = fc.groupby("coin").agg(n=("ex", "size"), mean_ex=("ex", "mean"))
    fa = d[d["reg"] == "falling agitated"].copy()
    fa["q"] = pd.qcut(fa["downshare"].rank(method="first"), 3, labels=False)
    out["fa_downshare_terc"] = fa.groupby("q").agg(n=("ex", "size"), ds=("downshare", "mean"), mean_ex=("ex", "mean"))
    out["fa_by_year_slope"] = fa.groupby("year").apply(lambda g: clus(g, "downshare") if len(g) >= 15 else pd.Series({"n": len(g), "mean_ex": g["ex"].mean()}))
    fc = fc.copy()
    fc["qa"] = pd.qcut(fc["age"].rank(method="first"), 3, labels=False)
    out["fc_age_terc"] = fc.groupby("qa").agg(n=("ex", "size"), age=("age", "mean"), mean_ex=("ex", "mean"))
    fc["qv"] = pd.qcut(fc["vol20"].rank(method="first"), 3, labels=False)
    out["fc_vol_terc"] = fc.groupby("qv").agg(n=("ex", "size"), vol=("vol20", "mean"), mean_ex=("ex", "mean"))
    return out
