def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            loss = (-r.clip(upper=0))
            s = loss.rolling(20).sum()
            top3 = loss.rolling(20).apply(lambda x: np.sort(x)[-3:].sum(), raw=True)
            even = 1 - top3 / s.replace(0, np.nan)
            ret20 = c / c.shift(20) - 1
            for h in (5, 10, 20):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({
                    "coin": coin, "w": w, "h": h, "ts": b["timestamp"].values[idx],
                    "reg": (b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)).values[idx],
                    "ret20": ret20.values[idx], "even": even.values[idx], "fwd": fwd.values[idx],
                    "fc": b["forecast"].values[idx]})
                rows.append(d)
    D = pd.concat(rows).dropna(subset=["fwd", "ret20"])
    D["drift"] = D.groupby(["coin", "h"])["fwd"].transform("mean")
    D["ex"] = D["fwd"] - D["drift"]

    def stat(g):
        dd = g.groupby("ts")["ex"].sum()
        n = len(g); nd = len(dd)
        m = g["ex"].mean()
        se = np.sqrt((dd - dd.mean() * 0 - g["ex"].mean() * g.groupby("ts").size()).pow(2).sum()) / n if n > 1 else np.nan
        return pd.Series({"n": n, "days": nd, "mean_ex": m, "t": m / se if se and se > 0 else np.nan, "mean_fwd": g["fwd"].mean()})

    D["fall"] = np.where(D["ret20"] < 0, "fall", "up")
    out = {}
    out["by regime x fall x h"] = D.groupby(["reg", "fall", "h"]).apply(stat).round(4)
    cc = D[(D.reg == "choppy calm") & (D.ret20 < 0)].copy()
    cc["depth"] = cc.groupby("h")["ret20"].transform(lambda x: pd.qcut(x, 3, labels=["deep", "mid", "shallow"]))
    out["choppy calm falls by depth"] = cc.groupby(["h", "depth"]).apply(stat).round(4)
    cc["evq"] = cc.groupby("h")["even"].transform(lambda x: pd.qcut(x, 3, labels=["uneven", "midev", "even"], duplicates="drop"))
    out["choppy calm falls by evenness"] = cc.groupby(["h", "evq"]).apply(stat).round(4)
    out["choppy calm falls by coin h10"] = cc[cc.h == 10].groupby("coin").apply(stat).round(4)
    ca = D[(D.reg == "choppy agitated") & (D.ret20 < 0)].copy()
    if len(ca) > 10:
        ca["depth"] = ca.groupby("h")["ret20"].transform(lambda x: pd.qcut(x, 3, labels=["deep", "mid", "shallow"], duplicates="drop"))
        out["choppy agitated falls by depth"] = ca.groupby(["h", "depth"]).apply(stat).round(4)
    out["corr ret20 vs ex, choppy calm, by h"] = D[D.reg == "choppy calm"].groupby("h").apply(lambda g: g["ret20"].corr(g["ex"])).round(3)
    return out
