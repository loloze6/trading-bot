def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(b) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = (np.mean(allr), np.std(allr, ddof=1))
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            o, h, l, c = b["open"], b["high"], b["low"], b["close"]
            rng = (h - l)
            mr = rng.rolling(20).mean().shift(1)
            low20 = l.rolling(20).min().shift(1)
            high20 = h.rolling(20).max().shift(1)
            ar = c.pct_change().abs().rolling(20).mean().shift(1)
            f = pd.DataFrame({
                "coin": coin, "w": w,
                "lowshadow": (np.minimum(o, c) - l) / mr,
                "upshadow": (h - np.maximum(o, c)) / mr,
                "clv": (c - l) / rng.replace(0, np.nan),
                "width": rng / mr,
                "ret1": c.pct_change() / ar,
                "ret5": (c / c.shift(5) - 1) / ar,
                "ret20": (c / c.shift(20) - 1) / ar,
                "pos20": (c - low20) / (high20 - low20),
                "pierce": ((l < low20) & (c >= low20)).astype(float),
                "dowk": pd.to_datetime(b["timestamp"]).dt.weekday,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "cc": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm"),
                "alloc": b["postRebalance_current_allocation"],
            })
            fwd = c.shift(-H) / c - 1
            f["unus"] = (fwd - drift[coin][0]) / 1.0
            f["str"] = (fwd - drift[coin][0]) / drift[coin][1]
            grid = np.zeros(len(b), bool); grid[np.arange(0, len(b), H)] = True
            f["grid"] = grid
            f["ts"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(f)
    df = pd.concat(rows, ignore_index=True)
    cc = df[df.cc & df.grid & df.unus.notna()]
    out = {"n choppy calm grid cases": len(cc), "share cc of all bars": float(df.cc.mean())}
    def grp(col, q=5):
        d = cc.dropna(subset=[col])
        d = d.assign(b=pd.qcut(d[col].rank(method="first"), q, labels=False))
        g = d.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), mean=("unus", "mean"),
                               sd=("unus", "std"), n=("unus", "size"))
        g["t"] = g["mean"] / (g["sd"] / np.sqrt(g["n"]))
        return g.drop(columns="sd").round(4)
    for col in ["lowshadow", "upshadow", "clv", "width", "ret1", "ret5", "ret20", "pos20"]:
        out["q_" + col] = grp(col)
    out["pierce"] = cc.groupby("pierce")["unus"].agg(["mean", "count", "std"]).round(4)
    out["dow"] = cc.groupby("dowk")["unus"].agg(["mean", "count"]).round(4)
    out["by coin"] = cc.groupby("coin")["unus"].agg(["mean", "count"]).round(4)
    out["by year"] = cc.groupby("year")["unus"].agg(["mean", "count"]).round(4)
    # other regimes, low shadow top quintile vs rest
    al = df[df.grid & df.unus.notna()].copy()
    al["reg"] = np.where(al.cc, "cc", "other")
    al["ls_hi"] = al.groupby("reg")["lowshadow"].transform(lambda s: s > s.quantile(0.8))
    out["lowshadow top20 by regime"] = al.groupby(["reg", "ls_hi"])["unus"].agg(["mean", "count"]).round(4)
    # book
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, w=w))
    D = pd.concat(dd)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    out["book ret by weekday"] = D.groupby("wd")["book_return"].agg(["mean", "count"]).round(5)
    tr = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values()])
    out["trades"] = tr.groupby("coin")["net_profit_loss_percent"].agg(["mean", "count", "median"]).round(3)
    out["trades dur"] = tr["duration_minutes"].describe().round(0)
    return out
