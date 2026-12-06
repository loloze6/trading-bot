def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    allret = {}
    for coin, wins in data["bars"].items():
        rs = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; r1 = c.pct_change()
            hh = b["high"].rolling(20, min_periods=20).max()
            sd = r1.rolling(20, min_periods=15).std()
            depth = (c - hh) / hh / sd
            for h in (1, 2, 3, 5):
                fwd = c.shift(-h) / c - 1
                pos = np.arange(len(b))
                grid = (pos % h == 0)
                df = pd.DataFrame({"coin": coin, "win": w, "h": h, "depth": depth, "up": r1 > 0,
                                   "ret1": r1, "fwd": fwd, "grid": grid,
                                   "tr": b["regime_trend"], "ag": b["regime_agitation"],
                                   "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                                   "year": pd.to_datetime(b["timestamp"]).dt.year})
                rows.append(df[grid])
            rs.append(r1.dropna())
        allret[coin] = pd.concat(rs).mean()
    d = pd.concat(rows, ignore_index=True)
    d = d.dropna(subset=["depth", "fwd"])
    d["drift"] = d["coin"].map(allret) * d["h"]
    d["ex"] = d["fwd"] - d["drift"]
    cc = d[(d.tr == "choppy") & (d.ag == "calm")].copy()
    out = {}
    def tclust(x):
        g = x.groupby("day")["ex"].sum()
        n = len(g)
        return x["ex"].mean(), (g.mean() / (g.std(ddof=1) / np.sqrt(n)) if n > 2 else np.nan), n
    res = []
    for h in (1, 2, 3, 5):
        x = cc[cc.h == h]
        for side in ("up", "down", "all"):
            y = x if side == "all" else x[x.up == (side == "up")]
            y = y.copy(); y["q"] = pd.qcut(y["depth"], 4, labels=["deep", "q2", "q3", "shallow"])
            for q, z in y.groupby("q", observed=True):
                m, t, n = tclust(z)
                res.append({"h": h, "side": side, "q": q, "mean_ex_%": round(m*100, 3), "t": round(t, 2), "days": n})
    out["choppy calm: excess fwd return by depth quartile (h days)"] = pd.DataFrame(res)
    x = cc[cc.h == 1]
    out["cc h1 corr depth vs ex (spearman, all/up/down)"] = pd.Series({
        k: round(stats.spearmanr(v["depth"], v["ex"])[0], 4) for k, v in
        {"all": x, "up": x[x.up], "down": x[~x.up]}.items()})
    bc = []
    for coin, z in x.groupby("coin"):
        for s, zz in (("up", z[z.up]), ("down", z[~z.up])):
            m, t, n = tclust(zz); bc.append({"coin": coin, "side": s, "mean_ex_%": round(m*100, 3), "t": round(t, 2), "n": n})
    out["cc h1 by coin and day side"] = pd.DataFrame(bc)
    by = []
    for y_, z in x.groupby("year"):
        for s, zz in (("up", z[z.up]), ("down", z[~z.up])):
            m, t, n = tclust(zz); by.append({"year": y_, "side": s, "mean_ex_%": round(m*100, 3), "t": round(t, 2), "n": n})
    out["cc h1 by year"] = pd.DataFrame(by)
    # other regimes, h1, deepest quartile vs rest, for context
    oth = []
    a = d[d.h == 1]
    for (tr, ag), z in a.groupby(["tr", "ag"]):
        if len(z) < 80: continue
        z = z.copy(); z["deep"] = z["depth"] <= z["depth"].quantile(0.25)
        for s in (True, False):
            m, t, n = tclust(z[z.deep == s]); oth.append({"tr": tr, "ag": ag, "deep": s, "mean_ex_%": round(m*100, 3), "t": round(t, 2), "n": n})
    out["h1 all regimes deepest quartile vs rest"] = pd.DataFrame(oth)
    # prior day size in cc: big up day / big down day
    x = x.copy(); x["r1z"] = x["ret1"]
    x["r1q"] = pd.qcut(x["ret1"], 5, labels=False)
    pr = []
    for q, z in x.groupby("r1q"):
        m, t, n = tclust(z); pr.append({"ret1_quint": q, "mean_ret1_%": round(z.ret1.mean()*100, 2), "mean_ex_%": round(m*100, 3), "t": round(t, 2), "n": n})
    out["cc h1 by today's return quintile"] = pd.DataFrame(pr)
    return out
