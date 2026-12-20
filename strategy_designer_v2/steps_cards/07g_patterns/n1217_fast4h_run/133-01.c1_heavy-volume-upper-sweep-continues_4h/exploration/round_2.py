def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            h, l, c, v = b["high"], b["low"], b["close"], b["volume"]
            ph = h.shift(1).rolling(6).max(); pl = l.shift(1).rolling(6).min()
            rng = (h - l).shift(1).rolling(30).mean()
            r1 = c / c.shift(1) - 1
            d = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "f3": c.shift(-3) / c - 1, "f6": c.shift(-6) / c - 1, "f12": c.shift(-12) / c - 1,
                "z1": r1 / r1.rolling(30).std(),
                "upbrk": (h > ph) & (c >= ph), "dnbrk": (l < pl) & (c <= pl),
                "upbeyond": (c - ph) / rng, "dnbeyond": (pl - c) / rng,
                "vr": v / v.shift(1).rolling(30).mean(),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            d["pos"] = np.arange(len(d))
            rows.append(d)
    A = pd.concat(rows)
    out = {}
    for hz, step in [("f3", 3), ("f6", 6), ("f12", 12)]:
        D = A[A["pos"] % step == 0].dropna(subset=[hz]).copy()
        D["ex"] = D[hz] - D.groupby("coin")[hz].transform("mean")
        D["day"] = D["ts"].dt.floor("D")
        D["year"] = D["ts"].dt.year

        def tclu(s, days):
            x = s - s.mean(); g = x.groupby(days).sum(); G = len(g)
            se = np.sqrt((g**2).sum() * G / (G - 1)) / len(s)
            return s.mean() / se if se > 0 else np.nan

        res = []
        for side, col, sign in [("upbrk", "upbeyond", 1), ("dnbrk", "dnbeyond", -1)]:
            S = D[D[side]].copy(); S["e"] = S["ex"] * sign
            res.append({"set": side + " all", "n": len(S), "mean_bp": S["e"].mean()*1e4,
                        "tot_bp": (S[hz]*sign).mean()*1e4, "t": tclu(S["e"], S["day"])})
            S["q"] = pd.qcut(S[col].rank(method="first"), 4, labels=False)
            for q, g in S.groupby("q"):
                res.append({"set": f"{side} beyond q{q}", "n": len(g), "mean_bp": g["e"].mean()*1e4,
                            "tot_bp": (g[hz]*sign).mean()*1e4, "t": tclu(g["e"], g["day"])})
            S["vq"] = pd.qcut(S["vr"].rank(method="first"), 4, labels=False)
            for q, g in S.groupby("vq"):
                res.append({"set": f"{side} vol q{q}", "n": len(g), "mean_bp": g["e"].mean()*1e4,
                            "tot_bp": (g[hz]*sign).mean()*1e4, "t": tclu(g["e"], g["day"])})
            for tr, g in S.groupby("trend"):
                res.append({"set": f"{side} trend {tr}", "n": len(g), "mean_bp": g["e"].mean()*1e4,
                            "tot_bp": (g[hz]*sign).mean()*1e4, "t": tclu(g["e"], g["day"])})
            for ag, g in S.groupby("agit"):
                res.append({"set": f"{side} agit {ag}", "n": len(g), "mean_bp": g["e"].mean()*1e4,
                            "tot_bp": (g[hz]*sign).mean()*1e4, "t": tclu(g["e"], g["day"])})
        out["breaks " + hz] = pd.DataFrame(res)
        if hz == "f6":
            S = D[D["upbrk"]].copy()
            out["upbrk f6 by year"] = S.groupby("year")["ex"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"]*1e4)
            out["upbrk f6 by coin"] = S.groupby("coin")["ex"].agg(["count", "mean"]).assign(mean=lambda x: x["mean"]*1e4)
            Z = D[D["z1"] > 2].copy()
            Z["zq"] = pd.qcut(Z["z1"].rank(method="first"), 3, labels=False)
            out["z1>2 f6 by tercile"] = Z.groupby("zq").apply(lambda g: pd.Series({"n": len(g), "mean_bp": g["ex"].mean()*1e4, "t": tclu(g["ex"], g["day"])}))
    return out
