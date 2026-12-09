def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            b["fwd"] = c.shift(-H) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            mabs = r.abs().rolling(30, min_periods=20).mean()
            sd = r.rolling(30, min_periods=20).std()
            rng5 = c.rolling(5).max() - c.rolling(5).min()
            b["quietW"] = rng5 / c / mabs
            b["ret5z"] = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
            b["ret20z"] = (c / c.shift(20) - 1) / (sd * np.sqrt(20))
            b["dd60"] = c / c.rolling(60, min_periods=30).max() - 1
            b["dd60z"] = b["dd60"] / (sd * np.sqrt(60))
            b["ret1z"] = r / sd
            # age of falling state within window
            f = (b["regime_trend"] == "falling").astype(int)
            grp = (f != f.shift()).cumsum()
            b["age"] = f.groupby(grp).cumsum()
            b["age"] = b["age"].where(f == 1)
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.dayofweek
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    A = pd.concat(rows, ignore_index=True)
    G = A[(A["pos"] % H == 0) & A["fwd"].notna()].copy()
    drift = G.groupby("coin")["fwd"].mean()
    G["ex"] = G["fwd"] - G["coin"].map(drift)
    G["reg"] = G["regime_trend"].astype(str) + " " + G["regime_agitation"].astype(str)
    out = {}
    def summ(df, key):
        g = df.groupby(key, observed=True)["ex"]
        res = pd.DataFrame({"n": g.size(), "mean_ex%": g.mean() * 100,
                            "t": g.mean() / (g.std() / np.sqrt(g.size())),
                            "mean_fwd%": df.groupby(key, observed=True)["fwd"].mean() * 100})
        return res.round(3)
    out["by regime"] = summ(G, "reg")
    F = G[G["regime_trend"] == "falling"].copy()
    for feat in ["quietW", "ret5z", "ret20z", "dd60z", "ret1z", "age"]:
        d = F.dropna(subset=[feat]).copy()
        d["q"] = pd.qcut(d[feat], 5, labels=False, duplicates="drop")
        s = summ(d, "q")
        s["feat_mean"] = d.groupby("q")[feat].mean().round(3)
        out["falling: " + feat + " quintile"] = s
    F2 = F.copy(); F2["ag"] = F2["regime_agitation"]
    out["falling by agitation"] = summ(F2, "ag")
    for reg in ["rising", "choppy"]:
        d = G[G["regime_trend"] == reg].dropna(subset=["ret20z"]).copy()
        d["q"] = pd.qcut(d["ret20z"], 5, labels=False)
        out[reg + ": ret20z quintile"] = summ(d, "q")
    # daily, falling regime, weekday of next-day return
    Af = A[(A["regime_trend"] == "falling") & A["fwd1"].notna()].copy()
    Af["ex"] = Af["fwd1"] - Af["fwd1"].mean()
    out["falling: weekday next-day (overlap-free 1d)"] = summ(Af, "wd")
    out["falling by year"] = summ(F, "yr")
    return out
