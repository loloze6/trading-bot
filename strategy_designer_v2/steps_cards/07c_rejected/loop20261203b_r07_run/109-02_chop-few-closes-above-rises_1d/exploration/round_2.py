import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            for h in (1, 2, 3, 5):
                fwd = np.full(n, np.nan); fwd[:n-h] = c[h:] / c[:n-h] - 1
                b[f"f{h}"] = fwd
            rank = np.full(n, np.nan); dist = np.full(n, np.nan)
            for t in range(30, n):
                prior = c[t-30:t]
                rank[t] = (prior <= c[t]).mean()
                dist[t] = c[t] / max(prior.max(), c[t]) - 1
            r5 = np.full(n, np.nan); r3 = np.full(n, np.nan); r1 = np.full(n, np.nan)
            r5[5:] = c[5:] / c[:-5] - 1; r3[3:] = c[3:] / c[:-3] - 1; r1[1:] = c[1:] / c[:-1] - 1
            b["rank"] = rank; b["dist"] = dist; b["r5"] = r5; b["r3"] = r3; b["r1"] = r1
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(n)
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            rows.append(b[["coin","win","pos","year","day","inreg","rank","dist","r5","r3","r1","forecast",
                           "f1","f2","f3","f5"]])
    d = pd.concat(rows, ignore_index=True)
    for h in (1,2,3,5):
        g = d[d.pos % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(drift)
    reg = d[d.inreg]
    out = {}
    # z-score each variable within regime
    res = []
    for h in (1,2,3,5):
        g = reg[reg.pos % h == 0].dropna(subset=["rank","r5","r3","r1",f"x{h}","dist"])
        for combo in (["rank","r5"], ["dist","r5"], ["rank","r3"], ["dist","r1"]):
            X = np.column_stack([np.ones(len(g))] + [g[v].values for v in combo])
            y = g[f"x{h}"].values
            beta, *_ = np.linalg.lstsq(X, y, rcond=None)
            resid = y - X @ beta
            s2 = resid @ resid / (len(y) - X.shape[1])
            se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
            res.append({"h": h, "vars": "+".join(combo), "n": len(g),
                        "t1": beta[1]/se[1], "t2": beta[2]/se[2]})
        # forecast vs rank alone
        gf = reg[reg.pos % h == 0].dropna(subset=["forecast", f"x{h}"])
        s = stats.linregress(gf["forecast"], gf[f"x{h}"])
        res.append({"h": h, "vars": "forecast alone", "n": len(gf), "t1": s.slope/s.stderr, "t2": np.nan})
    out["multiple regressions (regime, t per var)"] = pd.DataFrame(res)
    # dip near high: rank high and r5 negative vs others, 3d and 5d excess
    for h in (3,5):
        g = reg[reg.pos % h == 0].dropna(subset=["rank","r5",f"x{h}"]).copy()
        g["hi"] = np.where(g["rank"] >= 0.6, "rank>=.6", "rank<.6")
        g["pull"] = np.where(g["r5"] < 0, "r5<0", "r5>=0")
        out[f"{h}d excess by rank x r5 sign"] = g.groupby(["hi","pull"])[f"x{h}"].agg(["count","mean","std"])
    # r5 reversal 1d by r5 quintile, regime, with day-clustered t
    g = reg.dropna(subset=["r5","x1"]).copy()
    g["q"] = pd.qcut(g["r5"], 5, labels=False)
    out["1d excess by r5 quintile (regime, all bars)"] = g.groupby("q").agg(n=("x1","size"), r5=("r5","mean"), x1=("x1","mean"))
    # day-clustered slope t for dist on 3d
    g = reg[reg.pos % 3 == 0].dropna(subset=["dist","x3"])
    s = stats.linregress(g["dist"], g["x3"])
    res_ = g["x3"] - (s.intercept + s.slope*g["dist"])
    xc = g["dist"] - g["dist"].mean()
    sc = (xc*res_).groupby(g["day"]).sum()
    se_cl = np.sqrt((sc**2).sum()) / (xc**2).sum()
    out["3d dist slope: plain t, day-clustered t, days"] = f"{s.slope/s.stderr:.2f}, {s.slope/se_cl:.2f}, {g['day'].nunique()}"
    # per coin 3d dist
    pc = []
    for coin, gg in g.groupby("coin"):
        if len(gg) > 8:
            s = stats.linregress(gg["dist"], gg["x3"]); pc.append({"coin": coin, "n": len(gg), "t": s.slope/s.stderr})
    out["per coin 3d dist t"] = pd.DataFrame(pc)
    return out
