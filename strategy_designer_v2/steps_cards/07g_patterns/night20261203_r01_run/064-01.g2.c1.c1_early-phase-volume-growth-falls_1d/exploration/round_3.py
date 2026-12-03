def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; v = b["volume"]
            b["vr30"] = np.log(v.rolling(30).mean() / v.shift(30).rolling(30).mean())
            b["f10"] = c.shift(-10) / c - 1
            b["f5"] = c.shift(-5) / c - 1
            b["g10"] = (np.arange(len(b)) % 10 == 0)
            b["g5"] = (np.arange(len(b)) % 5 == 0)
            b["coin"] = coin; b["wn"] = int(str(w).lstrip("w"))
            b["ts"] = pd.to_datetime(b["timestamp"]); b["day"] = b["ts"].dt.floor("D")
            b["year"] = b["ts"].dt.year
            ra = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).astype(int)
            b["ra"] = ra.astype(bool)
            grp = (ra != ra.shift()).cumsum()
            b["age"] = ra.groupby(grp).cumsum()
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    for h in ["10", "5"]:
        g = B[B["g" + h] & B["f" + h].notna()]
        B["ex" + h] = B["f" + h] - B["coin"].map(g.groupby("coin")["f" + h].mean())
    def clustered(d, ex):
        d = d[["vr30", ex, "day"]].dropna()
        if len(d) < 15: return [len(d), np.nan, np.nan, np.nan, np.nan]
        z = (d["vr30"] - d["vr30"].mean()) / d["vr30"].std()
        # signed product: short when volume grew -> -z * ex
        p = -z * d[ex]
        s = p.groupby(d["day"]).sum()
        D = len(s); n = len(d)
        m = p.mean()
        se = np.sqrt((s - s.mean() * 0 - (p.mean()) * p.groupby(d["day"]).size()).pow(2).sum() * D / (D - 1)) / n
        rho = stats.spearmanr(d["vr30"], d[ex])[0]
        return [n, D, rho, m, m / se]
    res = []
    for h in ["10", "5"]:
        base = B[B["g" + h] & B["ex" + h].notna()]
        for name, sel in [("RA all", base["ra"]), ("RA age<=42", base["ra"] & (base["age"] <= 42)),
                          ("RA age>42", base["ra"] & (base["age"] > 42)), ("RA age>90", base["ra"] & (base["age"] > 90)),
                          ("RC all", base["rc"]), ("not RA", ~base["ra"])]:
            res.append([h, name] + clustered(base[sel], "ex" + h))
    out["vr30 short product (-z*ex), day-clustered t"] = pd.DataFrame(res, columns=["h", "set", "n", "days", "rho", "mean_prod", "t"])
    G = B[B["g5"] & B["ra"] & B["ex5"].notna() & B["vr30"].notna()].copy()
    G["q"] = pd.qcut(G["vr30"], 3, labels=["shrunk", "mid", "grown"])
    out["RA 5d by vr30 tercile and age"] = G.groupby([G["age"] > 42, "q"])["ex5"].agg(["count", "mean"])
    out["RA 5d by year: rho vr30"] = G.groupby("year").apply(lambda d: pd.Series({"n": len(d), "rho": stats.spearmanr(d["vr30"], d["ex5"])[0] if len(d) > 5 else np.nan}))
    out["RA 5d by coin: rho vr30"] = G.groupby("coin").apply(lambda d: pd.Series({"n": len(d), "rho": stats.spearmanr(d["vr30"], d["ex5"])[0] if len(d) > 5 else np.nan}))
    return out
