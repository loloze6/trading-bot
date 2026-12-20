def explore(data):
    import numpy as np, pandas as pd
    h = 3
    rows = []
    for coin, wins in data["bars"].items():
        rr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - h, h)
            rr.extend(list(c[idx + h] / c[idx] - 1))
        m, s = np.mean(rr), np.std(rr)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; v = b["volume"]
            prior_hi = hi.shift(1).rolling(6).max()
            rng = (hi - lo).shift(1).rolling(30).mean()
            vm = v.shift(1).rolling(30).mean()
            depth = (c - prior_hi) / rng
            vr = v / vm
            fwd = c.shift(-h) / c - 1
            fwd1 = c.shift(-1) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"g": np.arange(len(b)) // h, "brk": c > prior_hi, "fwd": fwd, "fwd1": fwd1,
                               "depth": depth, "vr": vr, "day": ts.dt.floor("D"), "year": ts.dt.year,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            df = df[df["brk"] & df["fwd"].notna() & df["depth"].notna() & df["vr"].notna()]
            df = df.groupby("g").head(1)
            df["un"] = df["fwd"] - m
            df["coin"] = coin; df["win"] = w
            rows.append(df)
    D = pd.concat(rows)
    D["prod"] = D["depth"] * D["vr"]
    D["pq"] = pd.qcut(D["prod"], 5, labels=False)
    def tday(x):
        n = len(x); mu = x["un"].mean()
        dev = x.groupby("day")["un"].apply(lambda s: (s - mu).sum())
        Dn = len(dev)
        se = np.sqrt((dev**2).sum() * Dn / (Dn - 1)) / n if Dn > 1 else np.nan
        q = x["un"]
        lo_, hi_ = q.quantile(0.01), q.quantile(0.99)
        return pd.Series({"n": n, "days": Dn, "mean_pct": mu * 100, "t": mu / se if se else np.nan,
                          "median_pct": q.median() * 100, "share_pos": (q > 0).mean(),
                          "winsor1_pct": q.clip(lo_, hi_).mean() * 100})
    out = {}
    top = D[D["pq"] == 4].copy()
    out["by_quintile_robust"] = D.groupby("pq").apply(tday)
    out["top_by_year"] = top.groupby("year").apply(tday)
    out["top_by_coin"] = top.groupby("coin").apply(tday)
    top["reg"] = top["trend"].astype(str) + "_" + top["agit"].astype(str)
    out["top_by_trend"] = top.groupby("trend").apply(tday)
    out["top_by_agit"] = top.groupby("agit").apply(tday)
    top["dec"] = pd.qcut(top["prod"], 4, labels=False)
    out["top_by_inner_quartile"] = top.groupby("dec").apply(tday)
    out["top_excl_DOGE"] = tday(top[top["coin"] != "DOGEUSD"]).to_frame().T
    out["corr_prod_un_spearman"] = float(D[["prod", "un"]].corr(method="spearman").iloc[0, 1])
    return out
