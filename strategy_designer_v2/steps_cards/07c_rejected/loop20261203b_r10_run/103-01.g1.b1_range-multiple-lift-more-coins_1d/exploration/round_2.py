def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            rng = (b["high"] - b["low"]) / b["close"]
            mult = rng / rng.rolling(20, min_periods=20).mean()
            mult90 = rng / rng.rolling(90, min_periods=60).mean()
            avg20_vs_90 = rng.rolling(20, min_periods=20).mean() / rng.rolling(90, min_periods=60).mean()
            mx3 = mult.rolling(3).max()
            ret1 = b["close"].pct_change()
            clv = ((b["close"] - b["low"]) / (b["high"] - b["low"])).replace([np.inf, -np.inf], np.nan)
            n = len(b)
            for h in (1, 3, 5, 10):
                fwd = b["close"].shift(-h) / b["close"] - 1
                for i in range(0, n, h):
                    if i + h >= n:
                        break
                    rows.append(dict(coin=coin, w=w, h=h, day=str(b["timestamp"].iloc[i])[:10],
                                     cc=(b["regime_trend"].iloc[i] == "choppy") and (b["regime_agitation"].iloc[i] == "calm"),
                                     mult=mult.iloc[i], mult90=mult90.iloc[i], comp=avg20_vs_90.iloc[i],
                                     mx3=mx3.iloc[i], dret=ret1.iloc[i], clv=clv.iloc[i], fwd=fwd.iloc[i]))
    df = pd.DataFrame(rows).dropna(subset=["fwd", "mult"])
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    cc = df[df.cc].copy()
    out = {}
    def reg(g, x):
        g = g.dropna(subset=[x])
        if len(g) < 10: return dict(n=len(g), t=np.nan)
        s = stats.linregress(g[x], g["ex"])
        return dict(n=len(g), slope=s.slope, t=s.slope / s.stderr)
    r = []
    for h, g in cc.groupby("h"):
        g = g.copy()
        g["dev"] = (g["mult"] - g["mult"].median()).abs()
        g["lmult"] = np.log(g["mult"])
        rr = dict(h=h)
        for x in ["lmult", "dev", "mult90", "comp", "mx3"]:
            rr["t_" + x] = reg(g, x)["t"]
        rr["n"] = len(g)
        r.append(rr)
    out["cc_t_by_signal_h"] = pd.DataFrame(r)
    q = []
    for h in (1, 3, 10):
        g = cc[cc.h == h].copy()
        g["q"] = pd.qcut(g["mult"], 4, labels=False)
        a = g.groupby("q").agg(n=("ex", "size"), mult=("mult", "mean"), ex=("ex", "mean"), tot=("fwd", "mean"))
        a["h"] = h
        q.append(a.reset_index())
    out["cc_quartiles_h1_3_10"] = pd.concat(q)
    g1 = cc[cc.h == 1].copy()
    g1["q"] = pd.qcut(g1["comp"], 3, labels=False)
    out["cc_h1_by_compression"] = g1.groupby("q").agg(n=("ex", "size"), comp=("comp", "mean"), ex=("ex", "mean"))
    g3 = cc[cc.h == 3].copy()
    g3["q"] = pd.qcut(g3["comp"], 3, labels=False)
    out["cc_h3_by_compression"] = g3.groupby("q").agg(n=("ex", "size"), comp=("comp", "mean"), ex=("ex", "mean"))
    g1["wide"] = np.where(g1["mult"] > g1["mult"].median(), "wide", "narrow")
    g1["cl"] = pd.cut(g1["clv"], [-0.01, 1/3, 2/3, 1.01], labels=["low", "mid", "high"])
    out["cc_h1_wide_x_close"] = g1.groupby(["wide", "cl"]).agg(n=("ex", "size"), ex=("ex", "mean"))
    # top vs bottom third t, h1 and h3, Welch
    r = []
    for h in (1, 3, 5):
        g = cc[cc.h == h].sort_values("mult")
        k = len(g) // 3
        lo, hi = g["ex"].iloc[:k], g["ex"].iloc[-k:]
        t = stats.ttest_ind(hi, lo, equal_var=False)
        r.append(dict(h=h, k=k, hi=hi.mean(), lo=lo.mean(), diff=hi.mean() - lo.mean(), t=t.statistic))
    out["cc_top_minus_bottom"] = pd.DataFrame(r)
    return out
