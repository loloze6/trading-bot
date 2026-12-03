def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]
            b["coin"] = coin; b["win"] = w
            b["r_next"] = c.shift(-1) / c - 1
            for k in [2, 3, 5]:
                b[f"r_next{k}"] = c.shift(-k) / c - 1
            b["r20p"] = c / c.shift(20) - 1
            b["r10p"] = c / c.shift(10) - 1
            hh = h.rolling(20, min_periods=10).max(); ll = l.rolling(20, min_periods=10).min()
            b["hi20pos"] = (c - ll) / (hh - ll)
            b["dd20"] = c / hh - 1
            b["cl"] = ((c - l) / (h - l)).where((h - l) > 0)
            b["vol20"] = (c / c.shift(1) - 1).rolling(20, min_periods=10).std()
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["i"] = np.arange(len(b))
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    allmean = df.groupby("coin")["r_next"].mean()
    df["mu"] = df["coin"].map(allmean)
    reg = df[(df.regime_trend == "choppy") & (df.regime_agitation == "calm")].copy()
    out = {}
    def ct(d, col):
        s = d.groupby("day")[col].apply(lambda x: (x - d[col].mean()).sum())
        D = len(s)
        se = np.sqrt((s ** 2).sum() * D / (D - 1)) / len(d)
        return d[col].mean() / se, D
    for k in [1, 3, 5]:
        rc = "r_next" if k == 1 else f"r_next{k}"
        g = reg[reg.i % k == 0].dropna(subset=[rc]).copy()
        g["s"] = -(g[rc] - k * g["mu"])
        g["s_tot"] = -g[rc]
        for col in ["r20p", "dd20", "hi20pos", "r10p"]:
            d = g.dropna(subset=[col]).copy()
            d["b"] = pd.qcut(d[col].rank(method="first"), 5, labels=False)
            res = []
            for bb, x in d.groupby("b"):
                t, D = ct(x, "s")
                res.append({"b": bb, "lo": x[col].min(), "hi": x[col].max(), "short_ex": x.s.mean(), "short_tot": x.s_tot.mean(), "t_day": t, "n": len(x), "days": D})
            out[f"h{k} q5 {col}"] = pd.DataFrame(res).set_index("b")
            if col == "dd20":
                lo = d[d.b <= 1]
                out[f"h{k} dd20 low2q by coin"] = lo.groupby("coin")["s"].agg(["mean", "count"])
                out[f"h{k} dd20 low2q by year"] = lo.groupby("yr")["s"].agg(["mean", "count"])
                out[f"h{k} spearman dd20 vs short"] = pd.Series({"rho": d[[col, "s"]].corr("spearman").iloc[0, 1], "n": len(d)})
    g = reg.dropna(subset=["r_next", "cl"]).copy()
    g["s"] = -(g["r_next"] - g["mu"])
    g["top"] = g.cl > g.cl.quantile(0.8)
    out["cl top quintile by coin"] = g[g.top].groupby("coin")["s"].agg(["mean", "count"])
    out["cl spearman h1"] = pd.Series({"rho": g[["cl", "s"]].corr("spearman").iloc[0, 1], "n": len(g)})
    t, D = ct(g, "s")
    out["overall h1 short_ex day-t"] = pd.Series({"mean": g.s.mean(), "t": t, "days": D})
    return out
