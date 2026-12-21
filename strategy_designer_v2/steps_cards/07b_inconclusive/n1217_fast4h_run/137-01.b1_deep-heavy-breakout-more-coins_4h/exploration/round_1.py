def explore(data):
    import numpy as np, pandas as pd
    rows = []
    hs = [1, 2, 3, 6, 12]
    drift = {}
    for coin, wins in data["bars"].items():
        # normal drift per h: non-overlapping returns over all windows
        for h in hs:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = (np.mean(rr), np.std(rr))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; v = b["volume"]
            prior_hi = hi.shift(1).rolling(6).max()
            rng = (hi - lo).shift(1).rolling(30).mean()
            vm = v.shift(1).rolling(30).mean()
            depth = (c - prior_hi) / rng
            vr = v / vm
            brk = (c > prior_hi)
            fc = b["forecast"]
            ts = pd.to_datetime(b["timestamp"])
            for h in hs:
                fwd = c.shift(-h) / c - 1
                grid = np.arange(len(b)) // h
                df = pd.DataFrame({"g": grid, "brk": brk, "fc": fc, "fwd": fwd, "depth": depth, "vr": vr,
                                   "day": ts.dt.floor("D"), "year": ts.dt.year, "hour": ts.dt.hour,
                                   "trend": b["regime_trend"], "agit": b["regime_agitation"]})
                df = df[df["brk"] & df["fwd"].notna() & df["depth"].notna()]
                df = df.groupby("g").head(1)
                m, s = drift[(coin, h)]
                df["un"] = df["fwd"] - m
                df["str"] = df["un"] / s
                df["coin"] = coin; df["win"] = w; df["h"] = h
                rows.append(df)
    D = pd.concat(rows)
    def tday(x):
        g = x.groupby("day")["un"].sum()
        n = len(x); mu = x["un"].mean()
        dev = x.groupby("day")["un"].apply(lambda s: (s - mu).sum())
        Dn = len(dev)
        se = np.sqrt((dev**2).sum() * Dn / (Dn - 1)) / n if Dn > 1 else np.nan
        return pd.Series({"n": n, "days": Dn, "mean_pct": mu * 100, "t": mu / se if se else np.nan, "strength": x["str"].mean()})
    out = {}
    out["by_h_all_breakouts"] = D.groupby("h").apply(tday)
    d3 = D[D["h"] == 3].copy()
    d3["prod"] = d3["depth"] * d3["vr"]
    d3["dq"] = pd.qcut(d3["depth"], 3, labels=["d_lo", "d_mid", "d_hi"])
    d3["vq"] = pd.qcut(d3["vr"], 3, labels=["v_lo", "v_mid", "v_hi"])
    d3["pq"] = pd.qcut(d3["prod"], 5, labels=False)
    out["h3_by_depth_x_vol"] = d3.groupby(["dq", "vq"]).apply(tday)
    out["h3_by_product_quintile"] = d3.groupby("pq").apply(tday)
    d3["reg"] = d3["trend"].astype(str) + "_" + d3["agit"].astype(str)
    out["h3_by_regime"] = d3.groupby("reg").apply(tday)
    out["h3_by_coin"] = d3.groupby("coin").apply(tday)
    out["h3_by_year"] = d3.groupby("year").apply(tday)
    d12 = D[D["h"] == 12].copy()
    d12["pq"] = pd.qcut(d12["depth"] * d12["vr"], 5, labels=False)
    out["h12_by_product_quintile"] = d12.groupby("pq").apply(tday)
    d12["reg"] = d12["trend"].astype(str) + "_" + d12["agit"].astype(str)
    out["h12_by_regime"] = d12.groupby("reg").apply(tday)
    d1 = D[D["h"] == 1].copy()
    d1["pq"] = pd.qcut(d1["depth"] * d1["vr"], 5, labels=False)
    out["h1_by_product_quintile"] = d1.groupby("pq").apply(tday)
    return out
