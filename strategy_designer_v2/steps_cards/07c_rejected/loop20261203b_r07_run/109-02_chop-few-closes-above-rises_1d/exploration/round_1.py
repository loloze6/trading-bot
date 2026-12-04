import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            for h in (1, 3, 5, 10, 20):
                fwd = np.full(n, np.nan)
                fwd[:n-h] = c[h:] / c[:n-h] - 1
                b[f"f{h}"] = fwd
            rank = np.full(n, np.nan); dist = np.full(n, np.nan); r30 = np.full(n, np.nan)
            r5 = np.full(n, np.nan)
            for t in range(30, n):
                prior = c[t-30:t]
                rank[t] = (prior <= c[t]).mean()
                dist[t] = c[t] / max(prior.max(), c[t]) - 1
                r30[t] = c[t] / c[t-30] - 1
            for t in range(5, n):
                r5[t] = c[t] / c[t-5] - 1
            b["rank"] = rank; b["dist"] = dist; b["r30"] = r30; b["r5"] = r5
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(n)
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            rows.append(b[["coin","win","pos","year","inreg","rank","dist","r30","r5","forecast",
                           "postRebalance_current_allocation","f1","f3","f5","f10","f20"]])
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per horizon on grid
    hz = {}
    for h in (1,3,5,10,20):
        g = d[d.pos % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(drift)
    reg = d[d.inreg]
    out["regime bars per coin"] = reg.groupby("coin").size()
    # slope t per horizon for rank, dist, r30, r5
    res = []
    for h in (1,3,5,10,20):
        g = reg[(reg.pos % h == 0)]
        for v in ("rank","dist","r30","r5"):
            gg = g[[v, f"x{h}"]].dropna()
            if len(gg) > 10:
                s = stats.linregress(gg[v], gg[f"x{h}"])
                res.append({"h": h, "var": v, "n": len(gg), "slope": s.slope, "t": s.slope / s.stderr})
    out["slope t by horizon and variable (regime)"] = pd.DataFrame(res)
    # quintiles of rank, 5d excess, regime
    g5 = reg[reg.pos % 5 == 0].dropna(subset=["rank","x5"]).copy()
    g5["rq"] = pd.cut(g5["rank"], [-0.01, 0.2, 0.4, 0.6, 0.8, 0.99, 1.01], labels=["0-.2",".2-.4",".4-.6",".6-.8",".8-.99","1.0"])
    out["5d excess by rank bucket (regime)"] = g5.groupby("rq")["x5"].agg(["count","mean","std"])
    g10 = reg[reg.pos % 10 == 0].dropna(subset=["rank","x10"]).copy()
    g10["rq"] = pd.cut(g10["rank"], [-0.01, 0.2, 0.4, 0.6, 0.8, 0.99, 1.01], labels=["0-.2",".2-.4",".4-.6",".6-.8",".8-.99","1.0"])
    out["10d excess by rank bucket (regime)"] = g10.groupby("rq")["x10"].agg(["count","mean","std"])
    # per coin slope t 5d
    pc = []
    for coin, gg in g5.groupby("coin"):
        if len(gg) > 8:
            s = stats.linregress(gg["rank"], gg["x5"]); pc.append({"coin": coin, "n": len(gg), "slope": s.slope, "t": s.slope/s.stderr})
    out["per coin slope 5d rank"] = pd.DataFrame(pc)
    py = []
    for y, gg in g5.groupby("year"):
        if len(gg) > 8:
            s = stats.linregress(gg["rank"], gg["x5"]); py.append({"year": y, "n": len(gg), "slope": s.slope, "t": s.slope/s.stderr})
    out["per year slope 5d rank"] = pd.DataFrame(py)
    # outside regime comparison
    o5 = d[(~d.inreg) & (d.pos % 5 == 0)].dropna(subset=["rank","x5"])
    s = stats.linregress(o5["rank"], o5["x5"])
    out["outside regime 5d slope t, n"] = f"t {s.slope/s.stderr:.2f}, n {len(o5)}"
    return out
