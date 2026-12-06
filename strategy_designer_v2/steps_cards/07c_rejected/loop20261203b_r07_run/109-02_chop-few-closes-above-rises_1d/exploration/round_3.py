import pandas as pd, numpy as np
from scipy import stats

def cl_t(x, y, day):
    s = stats.linregress(x, y)
    res = y - (s.intercept + s.slope * x)
    xc = x - x.mean()
    sc = (xc * res).groupby(day).sum()
    se = np.sqrt((sc ** 2).sum()) / (xc ** 2).sum()
    return s.slope / s.stderr, s.slope / se, day.nunique()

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
            rank = np.full(n, np.nan)
            for t in range(30, n):
                rank[t] = (c[t-30:t] <= c[t]).mean()
            r3 = np.full(n, np.nan); r3[3:] = c[3:] / c[:-3] - 1
            vol = pd.Series(c).pct_change().rolling(30).std().values
            b["rank"] = rank; b["r3"] = r3; b["r3v"] = r3 / (vol * np.sqrt(3))
            b["coin"] = coin; b["pos"] = np.arange(n)
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            rows.append(b[["coin","pos","day","year","inreg","rank","r3","r3v","forecast","f1","f2","f3","f5"]])
    d = pd.concat(rows, ignore_index=True)
    for h in (1,2,3,5):
        g = d[d.pos % h == 0]
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(g.groupby("coin")[f"f{h}"].mean())
    reg = d[d.inreg].copy()
    out = {}
    rr = reg.dropna(subset=["rank","forecast"])
    out["corr raw rank vs recorded forecast (regime)"] = round(np.corrcoef(rr["rank"], rr["forecast"])[0,1], 3)
    # score: rank (0..1) minus recent 3-day move in vol units, scaled
    reg["score"] = (reg["rank"] - 0.5) / 0.3 - reg["r3v"]
    res = []
    for h in (1,2,3,5):
        g = reg[reg.pos % h == 0].dropna(subset=["rank","score",f"x{h}"])
        for v in ("rank","score"):
            tp, tc, nd = cl_t(g[v], g[f"x{h}"], g["day"])
            res.append({"h": h, "var": v, "n": len(g), "t plain": tp, "t day-cl": tc, "days": nd})
    out["slope t, rank and rank-minus-dip score (regime)"] = pd.DataFrame(res)
    g = reg[reg.pos % 3 == 0].dropna(subset=["score","x3","f3"]).copy()
    g["sq"] = pd.qcut(g["score"], 3, labels=["low","mid","high"])
    out["3d by score tercile: n, excess, total"] = g.groupby("sq").agg(n=("x3","size"), excess=("x3","mean"), total=("f3","mean"))
    pc = []
    for coin, gg in g.groupby("coin"):
        if len(gg) > 8:
            s = stats.linregress(gg["score"], gg["x3"]); pc.append({"coin": coin, "n": len(gg), "t": s.slope/s.stderr})
    out["per coin 3d score t"] = pd.DataFrame(pc)
    py = []
    for y, gg in g.groupby("year"):
        if len(gg) > 8:
            s = stats.linregress(gg["score"], gg["x3"]); py.append({"year": y, "n": len(gg), "t": s.slope/s.stderr})
    out["per year 3d score t"] = pd.DataFrame(py)
    return out
