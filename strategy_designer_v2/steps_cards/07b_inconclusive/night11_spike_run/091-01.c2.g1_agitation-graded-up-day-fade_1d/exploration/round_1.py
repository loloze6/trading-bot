def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        rr = []
        for w, b in ws.items():
            c = b["close"].astype(float).values
            rr.append(pd.Series(c).pct_change().dropna())
        drift[coin] = pd.concat(rr).mean()
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            f = b["forecast"].astype(float).values
            ts = pd.to_datetime(b["timestamp"])
            r1 = pd.Series(c).pct_change()
            sd30 = r1.rolling(30).std()
            z = (r1 / sd30).values
            n = len(c)
            for i in range(n):
                if f[i] < 0:
                    d = {"coin": coin, "win": w, "year": ts.iloc[i].year, "f": f[i], "z": z[i],
                         "day": ts.iloc[i].normalize()}
                    for h in [1, 2, 3, 5]:
                        d[f"g{h}"] = -(c[i+h]/c[i]-1 - h*drift[coin]) if i+h < n else np.nan
                    d["sd30"] = sd30.iloc[i]
                    d["ret60"] = c[i]/c[i-60]-1 if i >= 60 else np.nan
                    rows.append(d)
    df = pd.DataFrame(rows)
    def summ(g, col="g1"):
        x = g[col].dropna()
        return pd.Series({"n": len(x), "mean": x.mean(), "t": x.mean()/(x.std()/np.sqrt(len(x))) if len(x) > 2 else np.nan})
    out = {}
    out["by_horizon"] = pd.DataFrame({h: summ(df, h) for h in ["g1", "g2", "g3", "g5"]}).T
    out["by_coin"] = df.groupby("coin").apply(summ)
    out["by_year"] = df.groupby("year").apply(summ)
    out["by_window"] = df.groupby("win").apply(summ)
    df["fq"] = pd.qcut(df["f"].rank(method="first"), 5, labels=["most_neg", "q2", "q3", "q4", "least_neg"])
    out["by_forecast_quintile"] = df.groupby("fq").apply(summ)
    df["zq"] = pd.qcut(df["z"], 4)
    out["by_rise_z"] = df.groupby("zq").apply(summ)
    df["tq"] = pd.qcut(df["ret60"], 3)
    out["by_ret60"] = df.groupby("tq").apply(summ)
    out["by_fq_g3"] = df.groupby("fq").apply(lambda g: summ(g, "g3"))
    out["by_coin_g3"] = df.groupby("coin").apply(lambda g: summ(g, "g3"))
    out["drift"] = pd.Series(drift)
    return out
