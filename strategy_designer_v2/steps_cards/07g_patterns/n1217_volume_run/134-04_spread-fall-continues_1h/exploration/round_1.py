def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r24 = c / c.shift(24) - 1
            top3 = v.rolling(24).apply(lambda x: np.sort(x)[-3:].sum(), raw=True)
            tot = v.rolling(24).sum()
            share = top3 / tot
            medmean = v.rolling(24).median() / v.rolling(24).mean()
            relvol = tot / v.rolling(720, min_periods=240).mean() / 24
            r720 = c / c.shift(720) - 1
            fwd = c.shift(-48) / c - 1
            idx = np.arange(0, len(b), 48)
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "ts": pd.to_datetime(b["timestamp"].iloc[idx]).values,
                "r24": r24.iloc[idx].values, "share": share.iloc[idx].values,
                "medmean": medmean.iloc[idx].values, "relvol": relvol.iloc[idx].values,
                "r720": r720.iloc[idx].values,
                "fwd": fwd.iloc[idx].values,
                "trend": b["regime_trend"].iloc[idx].values,
                "agit": b["regime_agitation"].iloc[idx].values,
            })
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    df = df.dropna(subset=["fwd", "r24", "share"])
    drift = df.groupby("coin")["fwd"].transform("mean")
    sd = df.groupby("coin")["fwd"].transform("std")
    df["u"] = df["fwd"] - drift
    df["z"] = df["u"] / sd
    sd24 = df.groupby("coin")["r24"].transform("std")
    df["r24z"] = df["r24"] / sd24
    df["day"] = pd.to_datetime(df["ts"]).dt.floor("D")

    def tday(s, frame):
        g = frame.loc[s.index].groupby("day")["u"].sum()
        n = len(g)
        return g.mean() / (g.std() / np.sqrt(n)) if n > 2 else np.nan

    def summ(g):
        return pd.Series({"n": len(g), "mean_u%": 100 * g["u"].mean(),
                          "mean_z": g["z"].mean(),
                          "t_day": tday(g["u"], df)})

    out = {}
    df["r24q"] = pd.qcut(df["r24z"], 10, labels=False)
    out["by r24 decile"] = df.groupby("r24q").apply(summ)
    df["shq"] = pd.qcut(df["share"], 3, labels=["even", "mid", "burst"])
    big = df[(df["r24q"] <= 1) | (df["r24q"] >= 8)].copy()
    big["dir"] = np.where(big["r24q"] <= 1, "fall", "rise")
    out["big moves by dir x conc"] = big.groupby(["dir", "shq"]).apply(summ)
    df["rvq"] = pd.qcut(df["relvol"], 3, labels=["lowvol", "midvol", "highvol"])
    big = big.join(df["rvq"])
    out["big moves by dir x relvol"] = big.groupby(["dir", "rvq"]).apply(summ)
    out["big moves by dir x regime"] = big.groupby(["dir", "trend", "agit"]).apply(summ)
    out["all by regime"] = df.groupby(["trend", "agit"]).apply(summ)
    # slope of z on r24z by regime
    def slope(g):
        x = g["r24z"]; y = g["z"]
        if len(g) < 50: return pd.Series({"n": len(g), "beta": np.nan, "t": np.nan})
        bta = np.cov(x, y)[0, 1] / x.var()
        res = y - y.mean() - bta * (x - x.mean())
        se = np.sqrt(res.var() / (x.var() * (len(g) - 2)))
        return pd.Series({"n": len(g), "beta": bta, "t": bta / se})
    out["slope z on r24z by regime"] = df.groupby(["trend", "agit"]).apply(slope)
    out["slope by conc"] = df.groupby("shq").apply(slope)
    out["slope by relvol"] = df.groupby("rvq").apply(slope)
    df["hour"] = pd.to_datetime(df["ts"]).dt.hour
    out["n total"] = len(df)
    return out
