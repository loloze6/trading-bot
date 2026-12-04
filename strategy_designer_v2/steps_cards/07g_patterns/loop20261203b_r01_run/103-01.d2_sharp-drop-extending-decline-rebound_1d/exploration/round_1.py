import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        # drift per horizon over all windows (grid)
        drift = {}
        for h in (1, 3, 5):
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr.extend(c[idx + h] / c[idx] - 1)
            drift[h] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; o = b["open"]; hi = b["high"]; lo = b["low"]
            r1 = c.pct_change()
            mabs = r1.abs().rolling(20).mean()
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "z1": r1 / mabs,
                "prior5": (c.shift(1) / c.shift(6) - 1) / (mabs * np.sqrt(5)),
                "r20": (c / c.shift(20) - 1) / (mabs * np.sqrt(20)),
                "r60": c / c.shift(60) - 1,
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "rng": (hi - lo) / c / mabs,
                "body": (c - o) / (hi - lo).replace(0, np.nan),
                "dd20": c / c.rolling(20).max() - 1,
                "volz": b["volume"] / b["volume"].rolling(20).mean(),
            })
            for h in (1, 3, 5):
                fr = c.shift(-h) / c - 1
                d[f"x{h}"] = fr - drift[h]
                d[f"g{h}"] = (d["pos"] % h == 0) & fr.notna()
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    R = D[D["reg"]].copy()
    out["regime bars"] = len(R)
    out["regime bars by coin"] = R.groupby("coin").size()

    def binned(feat, h, q=5):
        s = R[R[f"g{h}"]].dropna(subset=[feat, f"x{h}"])
        s = s.copy(); s["b"] = pd.qcut(s[feat].rank(method="first"), q, labels=False)
        g = s.groupby("b").agg(lo=(feat, "min"), hi=(feat, "max"),
                               mean_x=(f"x{h}", "mean"), sd=(f"x{h}", "std"), n=(f"x{h}", "size"))
        g["t"] = g["mean_x"] / (g["sd"] / np.sqrt(g["n"]))
        return g.drop(columns="sd").round(4)

    for f in ["z1", "prior5", "r20", "r60", "clv", "rng", "body", "dd20", "volz"]:
        out[f"{f} h1"] = binned(f, 1)
        out[f"{f} h3"] = binned(f, 3)
    # weekday on 1d grid
    s = R[R["g1"]].copy(); s["wd"] = s["ts"].dt.weekday
    g = s.groupby("wd")["x1"].agg(["mean", "std", "size"]); g["t"] = g["mean"] / (g["std"] / np.sqrt(g["size"]))
    out["weekday h1"] = g.round(4)
    s["yr"] = s["ts"].dt.year
    g = s.groupby("yr")["x1"].agg(["mean", "size"])
    out["year h1"] = g.round(4)
    # overall regime excess
    for h in (1, 3, 5):
        s = R[R[f"g{h}"]][f"x{h}"].dropna()
        out[f"all regime h{h}"] = f"mean {s.mean():.4f} t {s.mean()/(s.std()/np.sqrt(len(s))):.2f} n {len(s)}"
    return out
