import numpy as np, pandas as pd

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            f3 = c / c.shift(3) - 1
            sw20 = r1.abs().rolling(20).mean()
            swz = (sw20 - sw20.rolling(60, min_periods=20).mean()) / sw20.rolling(60, min_periods=20).std()
            sw_rel = sw20 / r1.abs().rolling(120, min_periods=60).mean()
            f3z = (f3 - f3.rolling(60, min_periods=20).mean()) / f3.rolling(60, min_periods=20).std()
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for h in [1, 3, 7, 14]:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"coin": coin, "win": w, "h": h, "pos": idx,
                                  "ts": b["timestamp"].values[idx], "fwd": fwd.values[idx],
                                  "f3": f3.values[idx], "f3z": f3z.values[idx], "swz": swz.values[idx],
                                  "swrel": sw_rel.values[idx], "rc": rc.values[idx],
                                  "fc": b["forecast"].values[idx]})
                rows.append(d)
    df = pd.concat(rows).dropna(subset=["fwd"])
    df["mu"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["mu"]
    df["year"] = pd.to_datetime(df["ts"]).dt.year

    def stat(g):
        x = g["ex"]
        n = len(x)
        if n < 3:
            return pd.Series({"n": n, "mean_ex": x.mean(), "t": np.nan, "mean_fwd": g["fwd"].mean(), "days": g["ts"].nunique()})
        dev = (x - x.mean())
        s = dev.groupby(g["ts"]).sum()
        se = np.sqrt((s ** 2).sum()) / n
        return pd.Series({"n": n, "days": g["ts"].nunique(), "mean_ex": x.mean(), "t": x.mean() / se if se > 0 else np.nan,
                          "mean_fwd": g["fwd"].mean(), "share_up": (g["fwd"] > 0).mean()})

    rcd = df[df["rc"]].copy()
    out = {}
    rcd["fallside"] = np.where(rcd["f3"] < 0, "fell3", "rose3")
    out["by_h_fallside"] = rcd.groupby(["h", "fallside"]).apply(stat)
    out["all_rc_vs_rest_h7"] = df[df.h == 7].groupby("rc").apply(stat)
    r7 = rcd[rcd.h == 7].copy()
    r7["swz_t"] = pd.qcut(r7["swz"], 3, labels=["lo", "mid", "hi"])
    r7["swrel_t"] = pd.qcut(r7["swrel"], 3, labels=["lo", "mid", "hi"])
    r7["f3z_t"] = pd.qcut(r7["f3z"], 3, labels=["lo", "mid", "hi"])
    out["h7_swz_tercile"] = r7.groupby("swz_t").apply(stat)
    out["h7_swrel_tercile"] = r7.groupby("swrel_t").apply(stat)
    out["h7_f3z_tercile"] = r7.groupby("f3z_t").apply(stat)
    out["h7_fell_x_swz"] = r7.groupby(["fallside", "swz_t"]).apply(stat)
    out["h7_coin"] = r7.groupby(["coin", "fallside"]).apply(stat)
    out["h7_year"] = r7.groupby("year").apply(stat)
    r14 = rcd[rcd.h == 14].copy()
    r14["swz_t"] = pd.qcut(r14["swz"], 3, labels=["lo", "mid", "hi"])
    r14["f3z_t"] = pd.qcut(r14["f3z"], 3, labels=["lo", "mid", "hi"])
    out["h14_swz_tercile"] = r14.groupby("swz_t").apply(stat)
    out["h14_f3z_tercile"] = r14.groupby("f3z_t").apply(stat)
    r3 = rcd[rcd.h == 3].copy()
    r3["f3z_t"] = pd.qcut(r3["f3z"], 3, labels=["lo", "mid", "hi"])
    r3["swz_t"] = pd.qcut(r3["swz"], 3, labels=["lo", "mid", "hi"])
    out["h3_f3z_tercile"] = r3.groupby("f3z_t").apply(stat)
    out["h3_swz_tercile"] = r3.groupby("swz_t").apply(stat)
    return out
