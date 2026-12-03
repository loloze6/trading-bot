def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["loc"] = (b["close"] - b["low"]) / rng
            for h in (1, 2, 3, 5):
                b[f"r{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["ret20"] = b["close"] / b["close"].shift(20) - 1
            b["ret5"] = b["close"] / b["close"].shift(5) - 1
            b["r0"] = b["close"] / b["close"].shift(1) - 1
            b["nextloc"] = b["loc"].shift(-1)
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    drift_all = d[d.pos % 1 == 0].groupby("coin")["r1"].mean()
    fc = d[(d.regime_trend == "falling") & (d.regime_agitation == "calm")].copy()
    drift_fc = fc.groupby("coin")["r1"].mean()
    out = {}
    out["drift all vs fc by coin pct"] = pd.DataFrame({"all": drift_all*100, "fc": drift_fc*100})

    def clt(x, day):
        s = pd.Series(x.values, index=day.values)
        dev = (s - s.mean()).groupby(level=0).sum()
        G = len(dev)
        se = np.sqrt((dev**2).sum() * G/(G-1)) / len(s)
        return s.mean()/se, G

    # raw short-direction returns by loc band, h=1 and h=3 (non-overlap)
    res = []
    for h in (1, 2, 3, 5):
        g = fc[fc.pos % h == 0].dropna(subset=[f"r{h}", "loc"]).copy()
        g["band"] = pd.cut(g["loc"], [-0.01, 0.25, 0.5, 0.75, 0.9, 1.01])
        for bnd, gg in g.groupby("band", observed=True):
            raw = -gg[f"r{h}"]
            t, G = clt(raw, gg["day"])
            res.append({"h": h, "band": str(bnd), "n": len(gg), "days": G,
                        "raw_short_pct": raw.mean()*100, "t_cl": t,
                        "win_share_short": (raw > 0).mean()})
    out["raw short ret by loc band"] = pd.DataFrame(res)

    # upper half x 20d depth, raw short, h1 and h2, h3
    res = []
    for h in (1, 2, 3):
        g = fc[(fc.pos % h == 0) & (fc["loc"] > 0.5)].dropna(subset=[f"r{h}", "ret20"]).copy()
        g["dq"] = pd.qcut(g["ret20"], 3, labels=False)
        for q, gg in g.groupby("dq"):
            raw = -gg[f"r{h}"]
            t, G = clt(raw, gg["day"])
            res.append({"h": h, "ret20 tercile": q, "ret20mean": gg.ret20.mean(), "n": len(gg),
                        "raw_short_pct": raw.mean()*100, "t_cl": t})
    out["upper half raw short by 20d tercile"] = pd.DataFrame(res)

    # the day's own return: high close on an up day vs a down day
    g = fc[fc["loc"] > 0.5].dropna(subset=["r1", "r0"]).copy()
    g["r0q"] = pd.qcut(g["r0"], 4, labels=False)
    out["upper half next-day raw short by same-day return quartile"] = g.groupby("r0q").agg(
        n=("r1", "size"), r0mean=("r0", "mean"), short_pct=("r1", lambda x: -x.mean()*100))
    # 5-day bounce into the high close
    g["r5q"] = pd.qcut(g["ret5"], 4, labels=False)
    res = []
    for q, gg in g.groupby("r5q"):
        raw = -gg["r1"]; t, G = clt(raw, gg["day"])
        res.append({"ret5q": q, "ret5mean": gg.ret5.mean(), "n": len(gg), "short_pct": raw.mean()*100, "t_cl": t})
    out["upper half next-day short by 5d return quartile"] = pd.DataFrame(res)
    # by window
    out["upper half h1 short by window"] = g.groupby("win").agg(n=("r1", "size"), short_pct=("r1", lambda x: -x.mean()*100))
    # all falling calm days, raw short over horizons
    res = []
    for h in (1, 2, 3, 5):
        gg = fc[fc.pos % h == 0].dropna(subset=[f"r{h}"])
        raw = -gg[f"r{h}"]; t, G = clt(raw, gg["day"])
        res.append({"h": h, "n": len(gg), "raw_short_pct": raw.mean()*100, "t_cl": t})
    out["all fc raw short"] = pd.DataFrame(res)
    return out
