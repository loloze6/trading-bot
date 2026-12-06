def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10, 20]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            sma = c.rolling(20).mean()
            vol = c.pct_change().rolling(20).std()
            z = (c - sma) / (sma * vol)
            fc = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            ret5 = c / c.shift(5) - 1
            for i in range(len(b)):
                if not fc.iloc[i]:
                    continue
                r = {"coin": coin, "win": w, "pos": i, "z": z.iloc[i], "fc": b["forecast"].iloc[i],
                     "day": str(b["timestamp"].iloc[i])[:10], "ret5v": ret5.iloc[i] / vol.iloc[i] if vol.iloc[i] > 0 else np.nan,
                     "alloc": b["postRebalance_current_allocation"].iloc[i]}
                for h in H:
                    r[f"t{h}"] = c.iloc[i + h] / c.iloc[i] - 1 if i + h < len(b) else np.nan
                    r[f"f{h}"] = r[f"t{h}"] - drift[(coin, h)]
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {}
    def tday(g, col):
        s = g.groupby("day")[col].sum()
        x = g[col]
        if len(x) < 3: return (len(x), np.nan, np.nan, np.nan)
        se = np.sqrt(((s - s.index.map(g.groupby("day")[col].count()) * x.mean()) ** 2).sum()) / len(x)
        return (len(x), x.mean(), g[f"t{col[1:]}"].mean(), x.mean() / se)
    # all falling calm, grid per horizon, signed short = -f
    res = []
    for h in H:
        g = d[(d.pos % h == 0) & d[f"f{h}"].notna()].copy()
        g[f"f{h}"] = -g[f"f{h}"]; g[f"t{h}"] = -g[f"t{h}"]
        for name, sub in [("all falling calm", g), ("z<=-2", g[g.z <= -2]), ("-2<z<=0", g[(g.z > -2) & (g.z <= 0)]),
                          ("0<z<=2", g[(g.z > 0) & (g.z <= 2)]), ("z>2", g[g.z > 2]), ("z>0", g[g.z > 0])]:
            n, m, tm, t = tday(sub, f"f{h}")
            res.append({"h": h, "set": name, "n": n, "short unusual": m, "short total": tm, "t(day)": t})
    out["short-signed moves in falling calm by stretch and horizon"] = pd.DataFrame(res)
    # by year of falling calm short total over 10d grid
    g = d[(d.pos % 10 == 0) & d.f10.notna()].copy()
    g["year"] = g.day.str[:4]
    out["falling calm 10d short-signed unusual by year (all stretch)"] = g.assign(s=-g.f10).groupby("year")["s"].agg(["count", "mean"])
    # 5d return standardized (another stretch measure) vs forward 5/10
    g5 = d[(d.pos % 5 == 0) & d.f5.notna() & d.ret5v.notna()]
    g5 = g5.assign(q=pd.qcut(g5.ret5v, 4, labels=["q1 low", "q2", "q3", "q4 high"]))
    out["5d return/vol quartile -> short-signed f5"] = g5.groupby("q", observed=True)["f5"].agg(lambda x: -x.mean()).to_frame("short f5").join(g5.groupby("q", observed=True)["f5"].count().rename("n"))
    out["spearman ret5v vs f5"] = f"{stats.spearmanr(g5.ret5v, g5.f5).correlation:.3f}, n={len(g5)}"
    # strategy's own: book on falling calm days
    bk = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            r1 = b["close"].shift(-1) / b["close"] - 1
            pos = b["postRebalance_current_allocation"]
            m = pos.abs() > 0
            bk.append(pd.DataFrame({"g": (pos * r1)[m], "w": w}))
    bk = pd.concat(bk)
    out["position gain per bar by window (in position)"] = bk.groupby("w")["g"].agg(["count", "mean"])
    return out
