def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(pd.Series(c).pct_change().dropna())
        mu = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(60, min_periods=20).std()
            m = r.rolling(60, min_periods=20).mean()
            z = (r - m) / sd
            ac = r.rolling(60, min_periods=40).corr(r.shift(1))
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r": r, "z": z, "ac": ac, "mu": mu,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "inreg": (b["regime"] == "trending"),
                "fc": b["forecast"].astype(float),
            })
            for h in [1, 2, 3, 5, 10]:
                d[f"f{h}"] = c.shift(-h) / c - 1 - mu * h
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D.dropna(subset=["r"])
    D = D[D["r"] != 0]
    D["sgn"] = np.sign(D["r"])
    D["cont1"] = D["sgn"] * D["f1"]

    def tstat(x, day):
        x = pd.Series(x.values, index=day.values).dropna()
        if len(x) < 5:
            return np.nan
        g = (x - x.mean()).groupby(level=0).sum()
        se = np.sqrt((g ** 2).sum()) / len(x)
        return x.mean() / se

    def summ(df, col="cont1"):
        x = df[col]
        return pd.Series({
            "n": x.notna().sum(),
            "mean_%": 100 * x.mean(),
            "t_day": tstat(x, df["day"]),
            "hit": (x > 0).mean(),
        })

    out = {}
    out["by detector regime"] = D.groupby("inreg").apply(summ)
    D2 = D.dropna(subset=["ac"])
    D2["acb"] = pd.cut(D2["ac"], [-1, -0.15, -0.05, 0, 0.05, 0.15, 1])
    out["by own 60d AC bucket"] = D2.groupby("acb").apply(summ)
    D["zb"] = pd.qcut(D["z"].abs(), 3, labels=["small", "mid", "large"])
    out["inreg x |z| tercile"] = D.groupby(["inreg", "zb"]).apply(summ)
    out["side x inreg"] = D.groupby(["inreg", "sgn"]).apply(summ)

    hr = []
    for h in [1, 2, 3, 5, 10]:
        g = D[D["pos"] % h == 0]
        for reg in [True, False]:
            x = g[g["inreg"] == reg]
            v = x["sgn"] * x[f"f{h}"]
            hr.append({"h": h, "inreg": reg, "n": v.notna().sum(),
                       "mean_%": 100 * v.mean(), "t_day": tstat(v, x["day"])})
    out["horizon"] = pd.DataFrame(hr)

    out["coin x inreg"] = D.groupby(["coin", "inreg"]).apply(summ)
    out["trend x inreg"] = D.groupby(["trend", "inreg"]).apply(summ)
    out["agit x inreg"] = D.groupby(["agit", "inreg"]).apply(summ)

    D["wg"] = pd.cut(D["win"].str[1:].astype(int), [0, 6, 12, 18],
                     labels=["w1-6", "w7-12", "w13-18"])
    out["windows x inreg"] = D.groupby(["wg", "inreg"]).apply(summ)
    return out
