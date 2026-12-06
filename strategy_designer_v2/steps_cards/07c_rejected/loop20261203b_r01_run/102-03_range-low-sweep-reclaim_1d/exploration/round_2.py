import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [1, 2, 3, 5]
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        for h in H:
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            o, hi, lo, c = b["open"], b["high"], b["low"], b["close"]
            rng = hi - lo
            mr = rng.shift(1).rolling(20).mean()
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "w": w, "pos": np.arange(len(b)),
                "ts": ts.dt.floor("D"), "year": ts.dt.year,
                "reg": ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values,
                "clv": ((c - lo) / rng.replace(0, np.nan)).values,
                "fallr": ((c.shift(1) - c) / mr).values,        # 1-day fall vs mean daily range
                "dropclose": ((hi - c) / mr).values,             # distance of close below the high vs range
                "shadow": ((np.minimum(o, c) - lo) / mr).values})
            for h in H:
                d["f%d" % h] = (c.shift(-h) / c - 1).values
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in H:
        D["x%d" % h] = D["f%d" % h] - D["coin"].map(lambda k: drift[(k, h)])
    R = D[D.reg]

    def stat(s, h):
        s = s[s["pos"] % h == 0].dropna(subset=["x%d" % h])
        if len(s) < 3:
            return [len(s), np.nan, np.nan, np.nan]
        g = s.groupby("ts")["x%d" % h].sum()
        t = g.mean() / (g.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan
        return [len(s), len(g), s["x%d" % h].mean() * 100, t]

    out = []
    R = R.copy()
    R["fq"] = pd.qcut(R.fallr, 5, labels=False, duplicates="drop")
    R["cq"] = pd.qcut(R.clv, 5, labels=False, duplicates="drop")
    for q in range(5):
        for h in [1, 3]:
            out.append(["fall q%d" % q, h] + stat(R[R.fq == q], h))
            out.append(["clv q%d" % q, h] + stat(R[R.cq == q], h))
    T = pd.DataFrame(out, columns=["group", "h", "cases", "days", "mean_x_pct", "t"])

    sl = {}
    for h in H:
        s = R[R.pos % h == 0].dropna(subset=["fallr", "clv", "x%d" % h])
        for v in ["fallr", "clv"]:
            lr = stats.linregress(s[v], s["x%d" % h])
            sl["x%d on %s" % (h, v)] = "%.4f t=%.2f n=%d" % (lr.slope, lr.slope / lr.stderr, len(s))
    s1 = R.dropna(subset=["fallr", "x1"])
    big = s1[s1.fallr > 0]
    bycoin = big.groupby("coin").apply(lambda g: pd.Series({
        "n": len(g), "slope": stats.linregress(g.fallr, g.x1).slope if len(g) > 5 else np.nan,
        "mean_x1_pct": g.x1.mean() * 100}))
    byyear = big.groupby("year").apply(lambda g: pd.Series({
        "n": len(g), "slope": stats.linregress(g.fallr, g.x1).slope if len(g) > 5 else np.nan,
        "mean_x1_pct": g.x1.mean() * 100}))
    nonreg = D[~D.reg].dropna(subset=["fallr", "x1"])
    nonreg = nonreg[nonreg.pos % 1 == 0]
    lrn = stats.linregress(nonreg.fallr, nonreg.x1)
    return {"quintiles": T, "slopes": pd.Series(sl),
            "down days by coin x1 slope on fall": bycoin,
            "down days by year": byyear,
            "nonreg x1 on fallr": "%.4f t=%.2f n=%d" % (lrn.slope, lrn.slope / lrn.stderr, len(nonreg)),
            "fall quintile cut points": pd.Series(R.fallr.quantile([.2, .4, .6, .8]).values)}
