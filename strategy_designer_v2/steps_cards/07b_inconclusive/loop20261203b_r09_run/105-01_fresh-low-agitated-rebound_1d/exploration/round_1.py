def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True).copy()
            n = len(b)
            low = b["low"].values; close = b["close"].values
            # days since 30-bar low, inside the window
            dsl = np.full(n, np.nan)
            for i in range(29, n):
                seg = low[i-29:i+1]
                dsl[i] = 29 - (len(seg) - 1 - np.argmin(seg[::-1]) if False else 0)  # placeholder
                j = np.argmin(seg)  # first occurrence
                # most recent occurrence of the min
                jm = len(seg) - 1 - np.argmin(seg[::-1])
                dsl[i] = (len(seg) - 1) - jm
            depth = np.full(n, np.nan)
            for i in range(29, n):
                depth[i] = close[i] / low[i-29:i+1].min() - 1
            ret20 = pd.Series(close).pct_change(20).values
            for h in (1, 3, 5, 10):
                fr = np.full(n, np.nan)
                fr[:n-h] = close[h:] / close[:n-h] - 1
                b[f"f{h}"] = fr
            b["dsl"] = dsl; b["depth"] = depth; b["ret20"] = ret20
            b["pos"] = np.arange(n); b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    # coin drift per horizon (all windows, non-overlapping)
    for h in (1, 3, 5, 10):
        drift = df[df.pos % h == 0].groupby("coin")[f"f{h}"].mean()
        df[f"x{h}"] = df[f"f{h}"] - df.coin.map(drift)
    reg = (df.regime_trend == "falling") & (df.regime_agitation == "agitated")
    d = df[reg & df.dsl.notna()].copy()
    out = {}
    out["regime coin counts"] = d.groupby("coin").size()
    d["fresh"] = pd.cut(d.dsl, [-1, 0, 2, 5, 10, 20, 30], labels=["0", "1-2", "3-5", "6-10", "11-20", "21-29"])
    res = []
    for h in (1, 3, 5, 10):
        g = d[d.pos % h == 0]
        t = g.groupby("fresh", observed=True)[f"x{h}"].agg(["mean", "count"])
        t["h"] = h
        res.append(t.reset_index())
    out["excess by freshness bucket and horizon"] = pd.concat(res).pivot(index="fresh", columns="h", values="mean").round(4)
    out["counts by bucket (h5 grid)"] = d[d.pos % 5 == 0].groupby("fresh", observed=True).size()
    # slope per horizon: excess on -dsl (fresher larger)
    sl = {}
    for h in (1, 3, 5, 10):
        g = d[(d.pos % h == 0)].dropna(subset=[f"x{h}"])
        r = stats.spearmanr(-g.dsl, g[f"x{h}"])
        lr = stats.linregress(-g.dsl, g[f"x{h}"])
        sl[h] = {"n": len(g), "spearman": r.correlation, "slope_t": lr.slope / lr.stderr}
    out["slope by horizon"] = pd.DataFrame(sl).T.round(3)
    g = d[d.pos % 5 == 0].dropna(subset=["x5"])
    pc = []
    for c, gg in g.groupby("coin"):
        lr = stats.linregress(-gg.dsl, gg.x5) if len(gg) > 5 else None
        pc.append({"coin": c, "n": len(gg), "mean_x5": gg.x5.mean(), "t": lr.slope / lr.stderr if lr else np.nan,
                   "fresh<=2": gg[gg.dsl <= 2].x5.mean(), "old>=11": gg[gg.dsl >= 11].x5.mean()})
    out["per coin h5"] = pd.DataFrame(pc).round(4)
    pw = []
    for w, gg in g.groupby("win"):
        pw.append({"win": w, "n": len(gg), "fresh<=2": gg[gg.dsl <= 2].x5.mean(), "old>=6": gg[gg.dsl >= 6].x5.mean()})
    out["per window h5"] = pd.DataFrame(pw).round(4)
    # depth and 20d return grading
    g["depthq"] = pd.qcut(g.depth, 3, labels=False, duplicates="drop")
    out["x5 by depth tercile"] = g.groupby("depthq").x5.agg(["mean", "count"]).round(4)
    g["r20q"] = pd.qcut(g.ret20, 3, labels=False, duplicates="drop")
    out["x5 by 20d return tercile"] = g.groupby("r20q").x5.agg(["mean", "count"]).round(4)
    out["x5 fresh(<=2) by r20 tercile"] = g[g.dsl <= 2].groupby("r20q").x5.agg(["mean", "count"]).round(4)
    return out
