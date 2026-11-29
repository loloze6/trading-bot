import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            if n < 400: continue
            r1 = np.r_[np.nan, c[1:]/c[:-1]-1]
            s = pd.Series(r1)
            usual = s.abs().rolling(180, min_periods=45).mean().values
            ret60 = np.full(n, np.nan); ret60[360:] = c[360:]/c[:-360]-1
            ret30 = np.full(n, np.nan); ret30[180:] = c[180:]/c[:-180]-1
            ret1d = np.full(n, np.nan); ret1d[6:] = c[6:]/c[:-6]-1
            sd30 = s.rolling(180, min_periods=120).std()
            agit = (sd30 > sd30.rolling(2190, min_periods=360).median()).values
            ts = pd.to_datetime(b["timestamp"])
            f6 = np.full(n, np.nan); f6[:n-6] = c[6:]/c[:n-6]-1
            f1 = np.full(n, np.nan); f1[:-1] = c[1:]/c[:-1]-1
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(n), "z1": r1/usual,
                              "z1d": ret1d/(usual*np.sqrt(6)), "ret60": ret60, "ret30": ret30,
                              "agit": agit, "sd30": sd30.values,
                              "falling": (b["regime"] == "unknown").values,
                              "hour": ts.dt.hour.values, "year": ts.dt.year.values,
                              "f6": f6, "f1": f1, "usual": usual})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    g = D[(D["pos"] % 6 == 0) & D["f6"].notna()].copy()
    drift = g.groupby("coin")["f6"].mean()
    g["x6"] = g["f6"] - g["coin"].map(drift)
    def summ(df, col, by):
        def f(x):
            v = x[col].dropna()
            if len(v) < 5: return pd.Series({"n": len(v), "mean%": np.nan, "t": np.nan})
            return pd.Series({"n": len(v), "mean%": 100*v.mean(), "t": v.mean()/(v.std()/np.sqrt(len(v)))})
        return df.groupby(by).apply(f)
    out = {}
    g["prof"] = np.where(g["ret60"] > .1, "rise", np.where(g["ret60"] < -.1, "fall", "chop")) + np.where(g["agit"], "_ag", "_calm")
    out["profile -> x6"] = summ(g, "x6", "prof")
    gf = g[g["ret60"] < -.1].copy()
    gf["zb"] = pd.cut(gf["z1"], [-99, -1, 0, 1, 2, 99])
    out["fall: agit x last bar z -> x6"] = summ(gf, "x6", ["agit", "zb"])
    gf["db"] = pd.cut(gf["ret60"], [-1, -.4, -.25, -.15, -.1])
    out["fall: depth60 x agit -> x6"] = summ(gf, "x6", ["agit", "db"])
    gf["d1b"] = pd.cut(gf["z1d"], [-99, -1, 0, 1, 2, 99])
    out["fall: 1d move z x agit -> x6"] = summ(gf, "x6", ["agit", "d1b"])
    fc = gf[~gf["agit"]]
    out["fall calm x6 by year"] = summ(fc, "x6", "year")
    out["fall calm x6 by coin"] = summ(fc, "x6", "coin")
    # hour effect robustness
    D["h16"] = D["hour"] == 16
    out["next bar after hour16 bar by year"] = summ(D[D["h16"]], "f1", "year")
    out["next bar after hour0 bar by year"] = summ(D[D["hour"] == 0], "f1", "year")
    out["next bar by hour, by coin (hour16)"] = summ(D[D["h16"]], "f1", "coin")
    return out
