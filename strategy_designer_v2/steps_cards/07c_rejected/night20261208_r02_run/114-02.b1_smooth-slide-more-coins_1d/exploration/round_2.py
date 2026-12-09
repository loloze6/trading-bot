def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            d = c.diff().abs()
            for P in (14, 28):
                b[f"r{P}"] = c / c.shift(P) - 1
                b[f"er{P}"] = (c - c.shift(P)).abs() / d.rolling(P).sum()
            for h in (7, 14, 21, 28):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            rows.append(b[["timestamp","coin","win","pos","regime_trend","regime_agitation",
                           "r14","er14","r28","er28","f7","f14","f21","f28"]])
    df = pd.concat(rows, ignore_index=True)
    df["wn"] = df["win"].str[1:].astype(int)
    out = {}
    def grid(h, off=0):
        g = df[(df["pos"] - off) % h == 0]
        g = g[g["pos"] >= off].dropna(subset=[f"f{h}"]).copy()
        mean_h = df[df["pos"] % h == 0].dropna(subset=[f"f{h}"]).groupby("coin")[f"f{h}"].mean()
        g["ex"] = g[f"f{h}"] - g["coin"].map(mean_h)
        g["exn"] = g["ex"] / g["coin"].map(df[df["pos"] % h == 0].groupby("coin")[f"f{h}"].std())
        return g
    def ct(y, X, day):
        X = np.column_stack([np.ones(len(y))] + [np.asarray(x, float) for x in X])
        y = np.asarray(y, float)
        XtX = np.linalg.inv(X.T @ X); b = XtX @ X.T @ y; e = y - X @ b
        S = pd.DataFrame(X * e[:, None]).groupby(np.asarray(day)).sum().values
        V = XtX @ (S.T @ S) @ XtX
        return b[1:], b[1:] / np.sqrt(np.diag(V)[1:])
    # 1. rises and falls, by horizon: size slope, smoothness slope controlling for size; ranks & winsorised
    res = []
    for h in (7, 14, 21, 28):
        g = grid(h).dropna(subset=["r28","er28"])
        for side in ("fall","rise"):
            s = g[g.r28 < 0] if side == "fall" else g[g.r28 > 0]
            a = s["r28"].abs(); 
            y = s["exn"].clip(s["exn"].quantile(.02), s["exn"].quantile(.98))
            sz = a.rank(pct=True); sm = s["er28"].rank(pct=True)
            dirn = -1 if side == "fall" else 1  # continuation sign
            b, t = ct(dirn*y, [sz, sm], s["timestamp"])
            b2, t2 = ct(dirn*y, [sz*sm], s["timestamp"])
            res.append({"h": h, "side": side, "n": len(s), "days": s["timestamp"].nunique(),
                        "t_size(cont+)": round(t[0],2), "t_smooth|size(cont+)": round(t[1],2),
                        "t_rank_score(cont+)": round(t2[0],2)})
    out["ranked, winsorised slopes; positive = continuation"] = pd.DataFrame(res)
    # 2. rises, 28d horizon: quintiles of r28*er28 on rises, std-normalised excess, other grid offsets
    res = []
    for off in (0, 7, 14, 21):
        g = grid(28, off).dropna(subset=["r28","er28"])
        s = g[g.r28 > 0].copy(); s["sc"] = s.r28 * s.er28
        s["q"] = pd.qcut(s["sc"].rank(method="first"), 4, labels=False)
        for q, ss in s.groupby("q"):
            res.append({"off": off, "q": q, "n": len(ss), "r28": round(ss.r28.mean(),3), "er": round(ss.er28.mean(),3),
                        "ex28": round(ss.ex.mean(),4), "med_ex28": round(ss.ex.median(),4), "exn": round(ss.exn.mean(),3)})
    out["rises: quartiles of score, 28d excess, by grid offset"] = pd.DataFrame(res)
    # 3. rises 28d by coin and by window half and by regime
    g = grid(28).dropna(subset=["r28","er28"]); s = g[g.r28 > 0].copy()
    s["sc"] = (s.r28 * s.er28).rank(pct=True)
    res = []
    for c, ss in s.groupby("coin"):
        if len(ss) >= 6:
            res.append({"coin": c, "n": len(ss), "rho": round(stats.spearmanr(ss.sc, ss.ex)[0],2)})
    out["rises 28d: spearman score vs excess by coin"] = pd.DataFrame(res)
    res = []
    for nm, ss in (("w1-w9", s[s.wn <= 9]), ("w10-w18", s[s.wn > 9])):
        b, t = ct(ss["exn"].clip(-3,3), [ss.sc], ss["timestamp"])
        res.append({"part": nm, "n": len(ss), "slope": round(b[0],3), "t": round(t[0],2)})
    for tr, ss in s.groupby("regime_trend"):
        if len(ss) >= 20:
            b, t = ct(ss["exn"].clip(-3,3), [ss.sc], ss["timestamp"])
            res.append({"part": "trend " + tr, "n": len(ss), "slope": round(b[0],3), "t": round(t[0],2)})
    for ag, ss in s.groupby("regime_agitation"):
        if len(ss) >= 20:
            b, t = ct(ss["exn"].clip(-3,3), [ss.sc], ss["timestamp"])
            res.append({"part": "agit " + ag, "n": len(ss), "slope": round(b[0],3), "t": round(t[0],2)})
    out["rises 28d: slope of normalised excess on score rank, by part"] = pd.DataFrame(res)
    # 4. falls 28d by regime trend and half
    s = g[g.r28 < 0].copy(); s["sc"] = (-s.r28 * s.er28).rank(pct=True)
    res = []
    for nm, ss in (("all", s), ("w1-w9", s[s.wn <= 9]), ("w10-w18", s[s.wn > 9])) + tuple(("trend "+k, v) for k, v in s.groupby("regime_trend")):
        if len(ss) >= 20:
            b, t = ct(-ss["exn"].clip(-3,3), [ss.sc], ss["timestamp"])
            res.append({"part": nm, "n": len(ss), "slope_cont": round(b[0],3), "t": round(t[0],2)})
    out["falls 28d: continuation slope on score rank, by part"] = pd.DataFrame(res)
    return out
