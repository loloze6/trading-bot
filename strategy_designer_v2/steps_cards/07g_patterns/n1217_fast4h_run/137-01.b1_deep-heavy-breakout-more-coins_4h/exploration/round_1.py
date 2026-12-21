def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        grids = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; v = b["volume"]
            b["fwd3"] = c.shift(-3) / c - 1
            b["fwd6"] = c.shift(-6) / c - 1
            b["ret1"] = c / c.shift(1) - 1
            ph = h.shift(1).rolling(6).max()
            rng = (h - l).shift(1).rolling(30).mean()
            b["depth"] = (c - ph) / rng
            b["volr"] = v / v.shift(1).rolling(30).mean()
            sd = b["ret1"].shift(1).rolling(30).std()
            b["z1"] = b["ret1"] / sd
            b["clv"] = (c - l) / (h - l).replace(0, np.nan)
            b["ret6b"] = c / c.shift(6) - 1
            b["z6"] = b["ret6b"] / (sd * np.sqrt(6))
            b["coin"] = coin; b["win"] = w
            g = b.iloc[::3].copy()
            grids.append(g)
        G = pd.concat(grids)
        drift = G["fwd3"].mean()
        G["u3"] = G["fwd3"] - drift
        G["u6"] = G["fwd6"] - G["fwd6"].mean()
        rows.append(G)
    A = pd.concat(rows).dropna(subset=["u3"])
    A["ts"] = pd.to_datetime(A["timestamp"])
    A["day"] = A["ts"].dt.floor("D").astype("int64")
    A["hour"] = A["ts"].dt.hour
    A["wd"] = A["ts"].dt.weekday
    A["reg"] = A["regime_trend"].astype(str) + " " + A["regime_agitation"].astype(str)

    def summ(df, col="u3"):
        d = df.dropna(subset=[col])
        s = d.groupby("day")[col].sum()
        n = len(d); D = len(s)
        if n < 30 or D < 5: return pd.Series({"n": n, "mean%": np.nan, "t": np.nan})
        m = d[col].mean()
        dev = (d[col] - m).groupby(d["day"]).sum()
        se = np.sqrt((dev**2).sum() * D / (D - 1)) / n
        return pd.Series({"n": n, "days": D, "mean%": 100 * m, "t": m / se})

    out = {}
    B = A[A["depth"] > 0].copy()
    B["dq"] = pd.qcut(B["depth"], 3, labels=["d_lo", "d_mid", "d_hi"])
    B["vq"] = pd.qcut(B["volr"], 3, labels=["v_lo", "v_mid", "v_hi"])
    out["breakout depth x vol u3"] = B.groupby(["dq", "vq"], observed=True).apply(summ).round(3)
    out["breakout by regime u3"] = B.groupby("reg").apply(summ).round(3)
    out["all bars by regime u3"] = A.groupby("reg").apply(summ).round(3)
    A["zq"] = pd.qcut(A["z1"], 10, labels=False, duplicates="drop")
    out["all bars by 1-bar z decile u3"] = A.groupby("zq").apply(summ).round(3)
    A["z6q"] = pd.qcut(A["z6"], 10, labels=False, duplicates="drop")
    out["all bars by 6-bar (1 day) z decile u6"] = A.groupby("z6q").apply(lambda d: summ(d, "u6")).round(3)
    out["by hour u3"] = A.groupby("hour").apply(summ).round(3)
    out["by weekday u3"] = A.groupby("wd").apply(summ).round(3)
    A["cq"] = pd.qcut(A["clv"], 5, labels=False, duplicates="drop")
    out["by close location quintile u3"] = A.groupby("cq").apply(summ).round(3)
    A["vr"] = pd.qcut(A["volr"], 5, labels=False, duplicates="drop")
    out["by vol ratio quintile u3 (all bars)"] = A.groupby("vr").apply(summ).round(3)
    return out
