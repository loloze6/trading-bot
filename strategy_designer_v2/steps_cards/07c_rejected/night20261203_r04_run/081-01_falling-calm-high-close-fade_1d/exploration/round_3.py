def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["loc"] = (b["close"] - b["low"]) / rng
            for h in (1, 2, 3):
                b[f"r{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["ret5"] = b["close"] / b["close"].shift(5) - 1
            b["ret10"] = b["close"] / b["close"].shift(10) - 1
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    fc = d[(d.regime_trend == "falling") & (d.regime_agitation == "calm")].copy()

    def clt(x, day):
        s = pd.Series(np.asarray(x), index=np.asarray(day))
        dev = (s - s.mean()).groupby(level=0).sum()
        G = len(dev)
        if G < 3: return np.nan, G
        se = np.sqrt((dev**2).sum() * G/(G-1)) / len(s)
        return s.mean()/se, G

    out = {}
    # lower vs upper half by 5d and 20d decline: is it interaction or decline alone?
    res = []
    for half, cond in (("upper", fc["loc"] > 0.5), ("lower", fc["loc"] <= 0.5)):
        for var in ("ret5", "ret10", "ret20"):
            g = fc[cond].dropna(subset=["r1", var]).copy()
            g["q"] = pd.qcut(g[var], 4, labels=False)
            for q, gg in g.groupby("q"):
                t, G = clt(-gg["r1"], gg["day"])
                res.append({"half": half, "var": var, "q": q, "varmean": gg[var].mean(), "n": len(gg),
                            "short_pct": -gg["r1"].mean()*100, "t_cl": t})
    out["next-day short by half and decline quartile"] = pd.DataFrame(res)

    # combined score: (loc-0.5)+ * (-ret5)+ ; and with ret20
    res = []
    for var in ("ret5", "ret10", "ret20"):
        for h in (1, 2, 3):
            g = fc[(fc.pos % h == 0) & (fc["loc"] > 0.5) & (fc[var] < 0)].dropna(subset=[f"r{h}"]).copy()
            g["score"] = (g["loc"] - 0.5) * (-g[var])
            g["q"] = pd.qcut(g["score"], 3, labels=False)
            for q, gg in g.groupby("q"):
                t, G = clt(-gg[f"r{h}"], gg["day"])
                res.append({"var": var, "h": h, "score tercile": q, "n": len(gg), "days": G,
                            "short_pct": -gg[f"r{h}"].mean()*100, "t_cl": t})
            t, G = clt(-g[f"r{h}"], g["day"])
            res.append({"var": var, "h": h, "score tercile": "all", "n": len(g), "days": G,
                        "short_pct": -g[f"r{h}"].mean()*100, "t_cl": t})
    out["upper half after decline, by combined score"] = pd.DataFrame(res)

    # where the ret5 effect holds: upper half, ret5 bottom quartile (all fc), by coin, window, year
    thr = fc["ret5"].quantile(0.25)
    g = fc[(fc["loc"] > 0.5) & (fc["ret5"] <= thr)].dropna(subset=["r1"])
    out["ret5 threshold (info)"] = thr
    out["upper & deep5 by coin"] = g.groupby("coin").agg(n=("r1", "size"), short_pct=("r1", lambda x: -x.mean()*100))
    out["upper & deep5 by window"] = g.groupby("win").agg(n=("r1", "size"), short_pct=("r1", lambda x: -x.mean()*100))
    out["upper & deep5 by year"] = g.groupby("year").agg(n=("r1", "size"), short_pct=("r1", lambda x: -x.mean()*100))
    # correlation of score with next-day short across upper-half with ret5<0
    gg = fc[(fc["loc"] > 0.5) & (fc["ret5"] < 0)].dropna(subset=["r1"])
    sc = (gg["loc"] - 0.5) * (-gg["ret5"])
    out["spearman score5 vs next-day short"] = float(pd.Series(sc.values).corr(pd.Series(-gg["r1"].values), method="spearman"))
    out["n score5"] = len(gg)
    return out
