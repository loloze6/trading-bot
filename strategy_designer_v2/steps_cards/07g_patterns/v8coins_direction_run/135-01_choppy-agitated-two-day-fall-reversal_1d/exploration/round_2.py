def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol = r1.rolling(30, min_periods=20).std()
            z = (c / c.shift(2) - 1) / (vol * np.sqrt(2))
            z1 = r1 / vol
            for h in (3, 5, 7, 10, 14):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                rows.append(pd.DataFrame({
                    "coin": coin, "w": w, "h": h,
                    "z": z.values[idx], "z1": z1.values[idx], "fwd": fwd.values[idx],
                    "us": (fwd.std() if False else np.nan),
                    "trend": b["regime_trend"].values[idx], "ag": b["regime_agitation"].values[idx],
                    "ts": pd.to_datetime(b["timestamp"]).dt.floor("D").values[idx],
                    "yr": pd.to_datetime(b["timestamp"]).dt.year.values[idx],
                }))
    df = pd.concat(rows, ignore_index=True).dropna(subset=["fwd"])
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["usual"] = df.groupby(["coin", "h"])["fwd"].transform("std")
    df["ex"] = df["fwd"] - df["drift"]
    df["reg"] = df["trend"].astype(str) + " " + df["ag"].astype(str)
    df = df.dropna(subset=["z"])

    def tday(g, col):
        n = len(g)
        if n < 3:
            return np.nan
        m = g[col].mean()
        ds = g.groupby("ts")[col].apply(lambda s: (s - m).sum())
        se = np.sqrt((ds ** 2).sum()) / n
        return m / se if se > 0 else np.nan

    # signed reversal measure: ex * -sign(z) * |z| weighting, by regime and horizon, split by side
    res = []
    for (reg, h), g in df.groupby(["reg", "h"]):
        for side, gg in (("after rise", g[g.z > 0]), ("after fall", g[g.z < 0])):
            if len(gg) < 5:
                continue
            gg = gg.copy()
            gg["rev"] = -np.sign(gg["z"]) * gg["ex"]
            gg["revs"] = gg["rev"] / gg["usual"]
            r = stats.linregress(gg["z"].abs(), gg["rev"]) if len(gg) > 4 else None
            res.append({"reg": reg, "h": h, "side": side, "n": len(gg), "days": gg.ts.nunique(),
                        "rev mean": gg["rev"].mean(), "t": tday(gg, "rev"),
                        "strength": gg["revs"].mean(),
                        "slope rev on |z|": r.slope, "slope t": r.slope / r.stderr if r.stderr > 0 else np.nan})
    R = pd.DataFrame(res)
    out["choppy agitated reversal by h and side"] = R[R.reg == "choppy agitated"].round(4)
    out["falling calm by h and side (rev>0 = reversal)"] = R[R.reg == "falling calm"].round(4)
    out["rising calm by h and side"] = R[R.reg == "rising calm"].round(4)
    out["rising agitated by h and side"] = R[R.reg == "rising agitated"].round(4)

    # choppy agitated after rise, h10 & h5: by coin and by year
    ca = df[(df.reg == "choppy agitated") & (df.z > 0) & df.h.isin([5, 10])].copy()
    ca["rev"] = -ca["ex"]
    out["CA after rise by coin"] = ca.groupby(["h", "coin"]).agg(n=("rev", "size"), mean=("rev", "mean")).round(4)
    out["CA after rise by year"] = ca.groupby(["h", "yr"]).agg(n=("rev", "size"), mean=("rev", "mean")).round(4)

    # agitated (any trend) after rise, h10
    ag = df[(df.ag == "agitated") & (df.z > 0) & (df.h == 10)].copy()
    ag["rev"] = -ag["ex"]
    out["agitated any trend after rise h10: n, mean, t"] = f"{len(ag)}, {ag.rev.mean():.4f}, {tday(ag,'rev'):.2f}"
    return out
