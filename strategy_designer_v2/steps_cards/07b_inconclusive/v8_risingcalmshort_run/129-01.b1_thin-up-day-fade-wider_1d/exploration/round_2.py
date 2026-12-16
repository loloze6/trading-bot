import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    H = [3, 5, 10]
    drift = {}
    rows = []
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values; v = df["volume"].values
            vm = pd.Series(v).shift(1).rolling(30, min_periods=30).mean().values
            # past 20-day range position and 5-day return as context
            n = len(df)
            day = pd.to_datetime(df["timestamp"]).dt.floor("D").astype("int64").values
            for t in range(5, n):
                if not (df["regime_trend"].iat[t] == "rising" and df["regime_agitation"].iat[t] == "calm"):
                    continue
                if not np.isfinite(vm[t]) or vm[t] <= 0 or v[t] <= 0 or c[t] <= c[t-1]:
                    continue
                r = {"coin": coin, "win": w, "t": t, "day": day[t], "lv": np.log(v[t]/vm[t]),
                     "upsize": c[t]/c[t-1]-1, "ret5": c[t]/c[t-5]-1,
                     "cpos": (c[t]-df["low"].iat[t])/max(df["high"].iat[t]-df["low"].iat[t],1e-12)}
                for h in H:
                    r[f"f{h}"] = -(c[t+h]/c[t]-1-drift[(coin,h)]) if t+h < n else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    d["cell"] = d["t"] // 5
    gd = d.groupby(["coin","win","cell"]).head(1).copy()
    def cl(g, col):
        x = g[["day", col]].dropna()
        if len(x) < 3: return pd.Series({"n": len(x), "days": x.day.nunique(), "mean%": np.nan, "t_day": np.nan})
        m = x[col].mean()
        s = (x[col]-m).groupby(x.day).sum()
        D = len(s)
        se = np.sqrt((s**2).sum()*D/(D-1))/len(x)
        return pd.Series({"n": len(x), "days": D, "mean%": 100*m, "t_day": m/se})
    out = {}
    gd["lvq"] = pd.qcut(gd["lv"], 5, labels=False)
    low = gd[gd.lvq == 0]
    out["lightest quintile: h3/h5/h10 day-clustered"] = pd.DataFrame({f"h{h}": cl(low, f"f{h}") for h in H})
    out["lightest quintile by coin h5"] = low.groupby("coin").apply(lambda g: cl(g, "f5"))
    out["lightest quintile by window h5"] = low.groupby("win").apply(lambda g: cl(g, "f5"))
    thin = gd[gd.lv < 0].copy()
    thin["lvh"] = pd.qcut(thin["lv"], 2, labels=["lighter","less light"])
    thin["szh"] = pd.qcut(thin["upsize"], 2, labels=["small","large"])
    out["thin: lightness half x up-size half h5"] = thin.groupby(["lvh","szh"]).apply(lambda g: cl(g, "f5"))
    thin["cph"] = pd.qcut(thin["cpos"], 2, labels=["close low in range","close high"])
    out["thin: close position half h5"] = thin.groupby("cph").apply(lambda g: cl(g, "f5"))
    thin["r5h"] = pd.qcut(thin["ret5"], 2, labels=["5d ret low","5d ret high"])
    out["thin: 5-day return half h5"] = thin.groupby("r5h").apply(lambda g: cl(g, "f5"))
    out["thin all h5 day-clustered"] = cl(thin, "f5")
    out["heavy all h5 day-clustered"] = cl(gd[gd.lv >= 0], "f5")
    return out
