def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean daily return over all windows
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(c[1:] / c[:-1] - 1)
        drift = np.nanmean(np.concatenate(allr)) if allr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            r = c.pct_change()
            vol = r.rolling(30, min_periods=20).std()
            sig = (2 * (c - (h + l) / 2) / c) / vol
            rng = ((h - l) / c) / vol
            pos = (c - l) / (h - l)
            fc = b["forecast"].astype(float)
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                "sig": sig, "rng": rng, "pos": pos,
                "fc": fc, "dfc": fc.diff(),
                "reg": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
            })
            for k in [1, 2, 3, 5]:
                df[f"f{k}"] = -(c.shift(-k) / c - 1) - (-drift * k)
            df["prev1"] = r  # signal day return
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d = d[d["reg"]].dropna(subset=["sig", "f1"])
    out = {}
    out["n regime bars"] = len(d)

    def tday(x, col):
        g = x.groupby("day")[col].sum()
        n = len(g)
        if n < 3: return (np.nan, n)
        m = x[col].mean()
        t = g.mean() / (g.std(ddof=1) / np.sqrt(n))
        return (m, t, n, len(x))

    # all regime bars by signal quintile (upper half and lower half)
    d["q"] = pd.qcut(d["sig"], 5, labels=["q1low", "q2", "q3", "q4", "q5high"])
    res = {}
    for q, x in d.groupby("q", observed=True):
        res[q] = {f"f{k}": x[f"f{k}"].mean() for k in [1, 2, 3, 5]}
        m, t, n, nc = tday(x.dropna(subset=["f1"]), "f1")
        res[q].update({"t1": t, "days": n, "sig_mean": x["sig"].mean()})
    out["short unusual move by signal quintile"] = pd.DataFrame(res).T

    # cases as the plan
    cs = d[(d["fc"] < 0) & (d["dfc"] <= -2)].copy()
    out["cases approx"] = len(cs)
    h = {}
    for k in [1, 2, 3, 5]:
        x = cs.dropna(subset=[f"f{k}"])
        m, t, n, nc = tday(x, f"f{k}")
        h[f"h{k}"] = {"mean": m, "t": t, "days": n, "cases": nc}
    out["cases by horizon (short, unusual)"] = pd.DataFrame(h).T

    def grp(col):
        r = {}
        for g, x in cs.groupby(col):
            r[g] = {"n": len(x), "mean": x["f1"].mean(),
                    "tstat": x["f1"].mean() / (x["f1"].std(ddof=1) / np.sqrt(len(x))) if len(x) > 2 else np.nan}
        return pd.DataFrame(r).T
    out["cases by coin"] = grp("coin")
    out["cases by year"] = grp("year")
    out["cases by window"] = grp("win")

    cs["rq"] = pd.qcut(cs["rng"], 3, labels=["narrow", "mid", "wide"])
    cs["pq"] = pd.qcut(cs["pos"], 3, labels=["lowpos", "midpos", "highpos"])
    out["cases by range tercile"] = cs.groupby("rq", observed=True)["f1"].agg(["count", "mean", "std"])
    out["cases by close position tercile"] = cs.groupby("pq", observed=True)["f1"].agg(["count", "mean", "std"])
    cs["upday"] = np.where(cs["prev1"] > 0, "signal day up", "signal day down")
    out["cases by signal day sign"] = cs.groupby("upday")["f1"].agg(["count", "mean", "std"])
    # outliers: median and trimmed
    out["cases f1 median"] = cs["f1"].median()
    out["cases f1 share >0"] = (cs["f1"] > 0).mean()
    out["cases f1 mean without top/bottom 2%"] = cs["f1"].clip(cs["f1"].quantile(0.02), cs["f1"].quantile(0.98)).mean()
    return out
