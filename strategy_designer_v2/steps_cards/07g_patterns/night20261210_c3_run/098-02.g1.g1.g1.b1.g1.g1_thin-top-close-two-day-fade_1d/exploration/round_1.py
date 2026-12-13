import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]; v = b["volume"]
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std()
            df = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "loc": (c - l) / (h - l).replace(0, np.nan),
                "zr1": r1 / sd20,
                "z5": (c / c.shift(5) - 1) / (sd20 * np.sqrt(5)),
                "z10": (c / c.shift(10) - 1) / (sd20 * np.sqrt(10)),
                "dist20": c / c.rolling(20).max() - 1,
                "range_z": ((h - l) / c) / ((h - l) / c).rolling(20).mean(),
                "vr": v / v.shift(1).rolling(20).mean(),
                "volreg": sd20 / r1.rolling(90).std(),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "f1": c.shift(-1) / c - 1,
                "f2": c.shift(-2) / c - 1,
                "f5": c.shift(-5) / c - 1,
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin over all windows (2-bar grid)
    g2 = d[d["pos"] % 2 == 0].dropna(subset=["f2"])
    drift2 = g2.groupby("coin")["f2"].mean()
    g5 = d[d["pos"] % 5 == 0].dropna(subset=["f5"])
    drift5 = g5.groupby("coin")["f5"].mean()
    g2 = g2.copy(); g2["u2"] = g2["f2"] - g2["coin"].map(drift2)
    g5 = g5.copy(); g5["u5"] = g5["f5"] - g5["coin"].map(drift5)
    rc2 = g2[g2["rc"]]; rc5 = g5[g5["rc"]]
    out["rc cases 2bar grid"] = len(rc2)
    out["rc mean u2 / t"] = f"{rc2['u2'].mean():.4f} t {stats.ttest_1samp(rc2['u2'],0).statistic:.2f}"
    def qtab(df, col, tgt, q=5):
        x = df.dropna(subset=[col, tgt]).copy()
        x["q"] = pd.qcut(x[col], q, labels=False, duplicates="drop")
        t = x.groupby("q")[tgt].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        t["xmid"] = x.groupby("q")[col].median()
        return t.round(4)
    for col in ["loc", "zr1", "z5", "z10", "dist20", "range_z", "vr", "volreg"]:
        out[f"rc u2 by {col}"] = qtab(rc2, col, "u2")
    for col in ["z5", "z10", "dist20", "range_z", "volreg"]:
        out[f"rc u5 by {col}"] = qtab(rc5, col, "u5")
    t = rc2.groupby("wd")["u2"].agg(["count", "mean", "std"]); t["t"] = t["mean"]/(t["std"]/np.sqrt(t["count"]))
    out["rc u2 by weekday"] = t.round(4)
    # book: largest loss days context
    return out
