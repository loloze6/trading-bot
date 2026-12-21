def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=15).std()
            z = r1 / sd
            ret20 = c / c.shift(20) - 1
            z3 = (c / c.shift(3) - 1) / (sd * np.sqrt(3))
            for h in (1, 3, 5):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(df), h)
                rows.append(pd.DataFrame({"coin": coin, "win": w, "h": h, "z": z.values[idx], "z3": z3.values[idx],
                    "ret20": ret20.values[idx], "fwd": fwd.values[idx],
                    "ag": df["regime_agitation"].values[idx], "tr": df["regime_trend"].values[idx],
                    "year": pd.to_datetime(df["timestamp"]).dt.year.values[idx]}))
    D = pd.concat(rows).dropna(subset=["fwd"])
    D["drift"] = D.groupby(["coin", "h"])["fwd"].transform("mean")
    D["ex"] = D["fwd"] - D["drift"]
    D = D.dropna(subset=["z", "ret20", "z3"])
    def reg(g, x):
        if len(g) < 15: return pd.Series({"n": len(g), "slope_%": np.nan, "t": np.nan})
        s = stats.linregress(g[x], g["ex"])
        return pd.Series({"n": len(g), "slope_%": 100 * s.slope, "t": s.slope / s.stderr})
    out["all bars: ex on z (1d move), by h, agitation"] = D.groupby(["h", "ag"]).apply(lambda g: reg(g, "z")).round(3)
    out["all bars: ex on z3 (3d move), by h, agitation"] = D.groupby(["h", "ag"]).apply(lambda g: reg(g, "z3")).round(3)
    out["falls only (z<0): ex on z, by h, agitation"] = D[D["z"] < 0].groupby(["h", "ag"]).apply(lambda g: reg(g, "z")).round(3)
    out["rises only (z>0): ex on z, by h, agitation"] = D[D["z"] > 0].groupby(["h", "ag"]).apply(lambda g: reg(g, "z")).round(3)
    a = D[(D["ag"] == "agitated")]
    out["agitated h1 ex on z by year"] = a[a["h"] == 1].groupby("year").apply(lambda g: reg(g, "z")).round(3)
    out["agitated h1 ex on z by coin"] = a[a["h"] == 1].groupby("coin").apply(lambda g: reg(g, "z")).round(3)
    out["agitated h1 ex on z by trend"] = a[a["h"] == 1].groupby("tr").apply(lambda g: reg(g, "z")).round(3)
    out["agitated h3 ex on z3 by trend"] = a[a["h"] == 3].groupby("tr").apply(lambda g: reg(g, "z3")).round(3)
    return out
