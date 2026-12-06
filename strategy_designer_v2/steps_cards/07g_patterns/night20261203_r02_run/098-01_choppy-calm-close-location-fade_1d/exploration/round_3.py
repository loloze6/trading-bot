def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]
            b["coin"] = coin; b["win"] = w
            b["r_next"] = c.shift(-1) / c - 1
            b["r_next2"] = c.shift(-2) / c - 1
            for k in [1, 2, 3, 5]:
                b[f"rp{k}"] = c / c.shift(k) - 1
            b["vol20"] = (c / c.shift(1) - 1).rolling(20, min_periods=10).std()
            b["rp3z"] = b["rp3"] / (b["vol20"].shift(3) * np.sqrt(3))
            b["cl"] = ((c - l) / (h - l)).where((h - l) > 0)
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["i"] = np.arange(len(b))
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    df["mu"] = df["coin"].map(df.groupby("coin")["r_next"].mean())
    reg = df[(df.regime_trend == "choppy") & (df.regime_agitation == "calm")].copy()
    out = {}
    def ct(d, col):
        s = d.groupby("day")[col].apply(lambda x: (x - d[col].mean()).sum())
        D = len(s)
        se = np.sqrt((s ** 2).sum() * D / (D - 1)) / len(d)
        return d[col].mean() / se, D
    for hk, rc in [(1, "r_next"), (2, "r_next2")]:
        g = reg[reg.i % hk == 0].dropna(subset=[rc]).copy()
        g["s"] = -(g[rc] - hk * g["mu"])
        for col in ["rp1", "rp2", "rp3", "rp5", "rp3z", "cl"]:
            d = g.dropna(subset=[col]).copy()
            d["b"] = pd.qcut(d[col].rank(method="first"), 5, labels=False)
            res = []
            for bb, x in d.groupby("b"):
                t, D = ct(x, "s")
                res.append({"b": bb, "lo": x[col].min(), "hi": x[col].max(), "short_ex": x.s.mean(), "t_day": t, "n": len(x), "days": D})
            r = pd.DataFrame(res).set_index("b")
            r["spearman_all"] = d[[col, "s"]].corr("spearman").iloc[0, 1]
            out[f"h{hk} q5 {col}"] = r
        d = g.dropna(subset=["rp3"]).copy()
        d["w"] = d["rp3"].clip(lower=0)
        d["ws"] = d["w"] / d["w"].mean() * d["s"]
        t, D = ct(d, "ws")
        out[f"h{hk} rise3 weighted short"] = pd.Series({"mean": d.ws.mean(), "t_day": t, "days": D})
        top = d[d.rp3 > d.rp3.quantile(0.6)]
        out[f"h{hk} rp3 top 40% by coin"] = top.groupby("coin")["s"].agg(["mean", "count"])
        out[f"h{hk} rp3 top 40% by year"] = top.groupby("yr")["s"].agg(["mean", "count"])
    g = reg.dropna(subset=["r_next", "rp3", "cl"]).copy()
    g["s"] = -(g["r_next"] - g["mu"])
    g["a"] = pd.qcut(g.rp3.rank(method="first"), 2, labels=["rp3 lo", "rp3 hi"])
    g["c"] = pd.qcut(g.cl.rank(method="first"), 2, labels=["cl lo", "cl hi"])
    out["h1 rp3 x cl"] = g.pivot_table(index="a", columns="c", values="s", aggfunc=["mean", "count"])
    return out
