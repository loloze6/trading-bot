def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        rs = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - 1)
            rs.extend(list(c[idx + 1] / c[idx] - 1))
        drift = np.mean(rs)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; r = c.pct_change()
            z = r / r.rolling(20).std()
            vr = b["volume"] / b["volume"].shift(1).rolling(20).mean()
            ca = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            for i in np.where((z >= 1.0) & ca)[0]:
                if i + 1 >= len(c):
                    continue
                rows.append({"coin": coin, "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date()),
                             "z": z.iloc[i], "vr": vr.iloc[i],
                             "f1": -(c.iloc[i + 1] / c.iloc[i] - 1 - drift)})
    df = pd.DataFrame(rows).dropna()
    def summ(g):
        s = g.groupby("day")["f1"].sum()
        t = s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) if len(s) > 2 else np.nan
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean_f1": g["f1"].mean(), "t_f1": t})
    out = {}
    df["zb"] = pd.cut(df["z"], [1, 1.5, 2, 99], right=False, labels=["1-1.5", "1.5-2", ">=2"])
    out["by_z_band"] = df.groupby("zb").apply(summ)
    df["vh"] = np.where(df["vr"] >= df["vr"].median(), "heavy", "light")
    out["z_band_x_volume"] = df.groupby(["zb", "vh"]).apply(summ)
    out["spearman_all_z>=1"] = df[["z", "vr", "f1"]].corr(method="spearman")
    big = df[df["z"] >= 2]
    out["z>=2_heavy_vs_light"] = big.groupby(big["vr"] >= big["vr"].median()).apply(summ)
    return out
