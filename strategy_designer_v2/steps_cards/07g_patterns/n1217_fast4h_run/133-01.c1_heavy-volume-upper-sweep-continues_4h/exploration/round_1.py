def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            h, l, c, o, v = b["high"], b["low"], b["close"], b["open"], b["volume"]
            ph = h.shift(1).rolling(6).max(); pl = l.shift(1).rolling(6).min()
            rng = (h - l).shift(1).rolling(30).mean()
            vr = v / v.shift(1).rolling(30).mean()
            f3 = c.shift(-3) / c - 1
            f6 = c.shift(-6) / c - 1
            r1 = c / c.shift(1) - 1
            vol30 = r1.rolling(30).std()
            d = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "f3": f3, "f6": f6, "r1": r1, "z1": r1 / vol30,
                "up": (h > ph) & (c < ph), "upbrk": (h > ph) & (c >= ph),
                "dn": (l < pl) & (c > pl), "dnbrk": (l < pl) & (c <= pl),
                "updepth": (h - ph) / rng, "upback": (ph - c) / rng,
                "dndepth": (pl - l) / rng, "dnback": (c - pl) / rng,
                "vr": vr, "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            d["pos"] = np.arange(len(d))
            d = d[d["pos"] % 3 == 0]
            rows.append(d)
    D = pd.concat(rows).dropna(subset=["f3"])
    D["ex3"] = D["f3"] - D.groupby("coin")["f3"].transform("mean")
    D["day"] = D["ts"].dt.floor("D")

    def tclu(s, days):
        x = s - s.mean()
        g = x.groupby(days).sum()
        G = len(g)
        se = np.sqrt((g**2).sum() * G / (G - 1)) / len(s)
        return s.mean() / se if se > 0 else np.nan

    def summ(mask, name, sign=1):
        s = D.loc[mask, "ex3"] * sign
        return {"group": name, "n": len(s), "mean_bp": s.mean() * 1e4,
                "t_clu": tclu(s, D.loc[mask, "day"])}

    out = []
    out.append(summ(D["up"], "upper sweep, long"))
    out.append(summ(D["upbrk"], "upper break close beyond, long"))
    out.append(summ(D["dn"], "lower sweep, long"))
    out.append(summ(D["dnbrk"], "lower break close beyond, long"))
    out.append(summ(~(D["up"] | D["dn"] | D["upbrk"] | D["dnbrk"]), "no pierce, long"))
    A = pd.DataFrame(out)

    # grading for sweeps by quintile of depth/back/volume
    grads = []
    for side, dep, bk in [("up", "updepth", "upback"), ("dn", "dndepth", "dnback")]:
        S = D[D[side]].copy()
        for col in [dep, bk, "vr"]:
            S["q"] = pd.qcut(S[col].rank(method="first"), 5, labels=False)
            for q, g in S.groupby("q"):
                grads.append({"side": side, "by": col, "q": q, "n": len(g),
                              "mean_bp": g["ex3"].mean() * 1e4, "t": tclu(g["ex3"], g["day"])})
    G = pd.DataFrame(grads)

    reg = []
    for side in ["up", "dn"]:
        S = D[D[side]]
        for (tr, ag), g in S.groupby(["trend", "agit"]):
            if len(g) > 50:
                reg.append({"side": side, "trend": tr, "agit": ag, "n": len(g),
                            "mean_bp": g["ex3"].mean() * 1e4, "t": tclu(g["ex3"], g["day"])})
    R = pd.DataFrame(reg)

    # large single-bar moves, z-scored, all bars
    D["zq"] = pd.cut(D["z1"], [-np.inf, -3, -2, -1, 1, 2, 3, np.inf])
    Z = D.groupby("zq").apply(lambda g: pd.Series({"n": len(g), "mean_bp": g["ex3"].mean()*1e4,
                                                    "t": tclu(g["ex3"], g["day"])}))
    D["hour"] = D["ts"].dt.hour
    H = D.groupby("hour").apply(lambda g: pd.Series({"n": len(g), "mean_bp": g["ex3"].mean()*1e4,
                                                     "t": tclu(g["ex3"], g["day"])}))
    return {"sweeps": A, "grading": G, "regimes": R, "after z1 move": Z, "by hour": H}
