import numpy as np, pandas as pd

def explore(data):
    bars = data["bars"]
    H = [1, 2, 3]
    drift = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            c = b["close"].values; n = len(c)
            for h in H:
                idx = np.arange(0, n - h, h)
                allr[h].extend(list(c[idx + h] / c[idx] - 1))
        drift[coin] = {h: np.mean(allr[h]) for h in H}
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values
            v = b["volume"].astype(float)
            vr = (v / v.shift(1).rolling(20).mean() - 1).values
            r1 = pd.Series(c).pct_change()
            sd = r1.shift(1).rolling(20).std().values
            z = (r1 / pd.Series(sd)).values
            rng = hi - lo
            loc = np.where(rng > 0, (c - lo) / rng, np.nan)
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            ts = pd.to_datetime(b["timestamp"])
            n = len(c)
            for i in range(0, n - 2, 2):
                if not rc[i] or np.isnan(z[i]) or np.isnan(loc[i]):
                    continue
                r = {"coin": coin, "win": w, "day": ts.iloc[i].floor("D"), "year": ts.iloc[i].year,
                     "z": z[i], "loc": loc[i], "vr": vr[i], "fc": b["forecast"].iloc[i]}
                for h in H:
                    if i + h < n:
                        r[f"u{h}"] = -((c[i+h] / c[i] - 1) - drift[coin][h])
                rows.append(r)
    df = pd.DataFrame(rows)

    def summ(g, col="u2"):
        g = g.dropna(subset=[col])
        if len(g) < 3:
            return pd.Series({"n": len(g), "days": np.nan, "mean%": np.nan, "t": np.nan})
        m = g[col].mean()
        dev = g.assign(dev=g[col] - m).groupby("day")["dev"].sum()
        se = np.sqrt((dev ** 2).sum()) / len(g)
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean%": 100 * m, "t": m / se})

    out = {}
    out["all_rc"] = summ(df)
    up = df[df["z"] > 0].copy()
    out["up_days_all"] = pd.DataFrame({h: summ(up, f"u{h}") for h in H}).T
    up["zq"] = pd.qcut(up["z"].rank(method="first"), 3, labels=["small", "mid", "large"])
    up["locq"] = pd.qcut(up["loc"].rank(method="first"), 3, labels=["lo", "mid", "hi"])
    out["up_by_z"] = up.groupby("zq").apply(summ)
    out["up_by_loc"] = up.groupby("locq").apply(summ)
    out["up_z_x_loc"] = up.groupby(["zq", "locq"]).apply(summ)
    df["zq5"] = pd.qcut(df["z"].rank(method="first"), 5, labels=["q1", "q2", "q3", "q4", "q5"])
    out["all_by_z5"] = df.groupby("zq5").apply(summ)
    big = up[up["zq"] == "large"]
    out["large_by_year"] = big.groupby("year").apply(summ)
    out["large_by_coin"] = big.groupby("coin").apply(summ)
    out["large_by_h"] = pd.DataFrame({h: summ(big, f"u{h}") for h in H}).T
    up["score"] = up["z"] * up["loc"]
    up["sq"] = pd.qcut(up["score"].rank(method="first"), 4, labels=["s1", "s2", "s3", "s4"])
    out["up_by_z_times_loc"] = up.groupby("sq").apply(summ)
    return out
