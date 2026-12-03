import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ret": r, "z": r / sd30,
                "loc": (b["high"] - b["close"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "range_z": ((b["high"] - b["low"]) / c.shift(1)) / sd30,
                "ret5z": c.pct_change(5) / (sd30 * np.sqrt(5)),
                "ret20z": c.pct_change(20) / (sd30 * np.sqrt(20)),
                "dist20": c / c.rolling(20, min_periods=20).max() - 1,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "alloc": b["postRebalance_current_allocation"],
            })
            for h in (1, 3, 5, 10, 20):
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    rc = d[d.rc].copy()
    out["rc coin-days, coins, windows"] = pd.Series({"n": len(rc), "coins": rc.coin.nunique(), "wins": rc.win.nunique()})
    # drift per coin per horizon (all windows, non-overlapping)
    drift = {}
    for h in (1, 3, 5, 10, 20):
        g = d[(d.pos % h == 0)]
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
    def table(sub, key, bins, h_list=(3, 5, 10, 20)):
        res = []
        for h in h_list:
            s = sub[sub.pos % h == 0].copy()
            s["u"] = -(s[f"f{h}"] - s.coin.map(drift[h]))  # short direction
            s["bin"] = pd.qcut(s[key], bins, duplicates="drop")
            g = s.groupby("bin", observed=True)["u"].agg(["mean", "count", "std"])
            g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
            g["h"] = h
            res.append(g.reset_index())
        return pd.concat(res)
    out["rc by z of day, short unusual"] = table(rc, "z", 5)
    out["rc by ret5z"] = table(rc, "ret5z", 5)
    out["rc by ret20z"] = table(rc, "ret20z", 5)
    out["rc by dist20"] = table(rc, "dist20", 5)
    out["rc by range_z"] = table(rc, "range_z", 5)
    # weekday on 1d, all rc days
    s = rc.copy(); s["u"] = -(s.f1 - s.coin.map(drift[1]))
    g = s.groupby("wd")["u"].agg(["mean", "count", "std"]); g["t"] = g["mean"]/(g["std"]/np.sqrt(g["count"]))
    out["rc weekday short unusual 1d"] = g
    # shock path: z<=-2 and loc<=0.25 in rc
    sh = rc[(rc.z <= -2) & (rc["loc"] <= 0.25)]
    path = {}
    for h in (1, 3, 5, 10, 20):
        u = -(sh[f"f{h}"] - sh.coin.map(drift[h]))
        path[h] = pd.Series({"mean": u.mean(), "n": u.count(), "t": u.mean()/(u.std()/np.sqrt(u.count()))})
    out["shock path short unusual"] = pd.DataFrame(path).T
    # contrast: z<=-2 high close (loc>=0.5)
    sh2 = rc[(rc.z <= -2) & (rc["loc"] >= 0.5)]
    p2 = {}
    for h in (1, 3, 5, 10, 20):
        u = -(sh2[f"f{h}"] - sh2.coin.map(drift[h]))
        p2[h] = pd.Series({"mean": u.mean(), "n": u.count(), "t": u.mean()/(u.std()/np.sqrt(u.count())) if u.count()>1 else np.nan})
    out["fall closing off low path"] = pd.DataFrame(p2).T
    # by window short unusual 5d in rc
    s = rc[rc.pos % 5 == 0].copy(); s["u"] = -(s.f5 - s.coin.map(drift[5]))
    out["rc by window 5d"] = s.groupby("win")["u"].agg(["mean", "count"])
    return out
