import numpy as np, pandas as pd

def explore(data):
    out = {}
    for h in (14, 28):
        recs = []
        for coin, wins in data["bars"].items():
            tmp, fr = [], []
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].astype(float)
                r1 = c.pct_change()
                r28 = c / c.shift(28) - 1
                vol = r1.rolling(90).std() * np.sqrt(28)
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                wn = int(w[1:])
                g = pd.DataFrame({"coin": coin, "half": "w1-9" if wn <= 9 else "w10-18",
                                  "day": b["timestamp"].iloc[idx].astype(str).str[:10].values,
                                  "r28": r28.iloc[idx].values, "r28z": (r28 / vol).iloc[idx].values,
                                  "fwd": fwd.iloc[idx].values,
                                  "reg": (b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)).iloc[idx].values})
                tmp.append(g); fr.append(fwd.iloc[idx])
            drift = pd.concat(fr).mean()
            for g in tmp:
                g["ex"] = g["fwd"] - drift
                recs.append(g)
        G = pd.concat(recs).dropna(subset=["ex", "r28z"])
        def summ(d):
            if len(d) < 5:
                return pd.Series({"n": len(d), "days": d["day"].nunique(), "mean": np.nan, "t": np.nan})
            m = d["ex"].mean()
            s = (d["ex"] - m).groupby(d["day"]).sum()
            se = np.sqrt((s ** 2).sum()) / len(d)
            return pd.Series({"n": len(d), "days": d["day"].nunique(), "mean": m, "t": m / se})
        for reg in ("choppy calm", "choppy agitated"):
            R = G[G.reg == reg].copy()
            R["dir"] = np.where(R["r28"] < 0, "fall", "rise")
            F = R[R.dir == "fall"].copy()
            if len(F) >= 9:
                F["dq"] = pd.qcut(F["r28z"], 3, labels=["deep", "mid", "shallow"])
                out[f"h{h} {reg} falls by depth"] = F.groupby("dq").apply(summ)
                out[f"h{h} {reg} falls by half"] = F.groupby("half").apply(summ)
                out[f"h{h} {reg} falls per coin mean"] = F.groupby("coin")["ex"].agg(["count", "mean"])
                # graded: signed product
                F["sp"] = F["ex"] * (-F["r28z"])
                m = F["sp"].mean(); s = (F["sp"] - m).groupby(F["day"]).sum()
                out[f"h{h} {reg} falls graded ex*depthz"] = pd.Series({"n": len(F), "mean": m, "t": m / (np.sqrt((s**2).sum()) / len(F))})
            out[f"h{h} {reg} by dir"] = R.groupby("dir").apply(summ)
    return out
