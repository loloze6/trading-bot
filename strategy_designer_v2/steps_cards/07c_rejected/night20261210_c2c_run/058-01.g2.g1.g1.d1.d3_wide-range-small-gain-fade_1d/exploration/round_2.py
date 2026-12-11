def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            b["sd"] = r1.rolling(30, min_periods=20).std()
            b["r1"] = r1
            b["r3"] = c / c.shift(3) - 1
            b["r5"] = c / c.shift(5) - 1
            hl = (b["high"] - b["low"]).astype(float)
            b["cl"] = np.where(hl > 0, (c - b["low"]) / hl, np.nan)
            b["rngz"] = hl / c.shift(1) / b["sd"]
            b["first_up"] = (r1 > 0) & (r1.shift(1) < 0)
            for h in (1, 2, 3, 5):
                b[f"f{h}"] = c.shift(-h) / c - 1
            b["fa"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["coin"] = coin; b["pos"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    drift = {h: df.groupby("coin")[f"f{h}"].mean() for h in (1, 2, 3, 5)}
    for h in (1, 2, 3, 5):
        df[f"ex{h}"] = df[f"f{h}"] - df["coin"].map(drift[h])
    df["z1"] = df["r1"] / df["sd"]; df["z3"] = df["r3"] / (df["sd"] * np.sqrt(3)); df["z5"] = df["r5"] / (df["sd"] * np.sqrt(5))
    fa = df[df["fa"]].copy()
    out = {}
    def tday(sub, col):
        s = sub.dropna(subset=[col]).groupby("day")[col].sum()
        n = sub[col].notna().sum()
        if len(s) < 3: return np.nan
        return s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) if s.std() > 0 else np.nan
    res = []
    up = fa[fa["r1"] > 0].dropna(subset=["z1"])
    up = up.assign(q=pd.qcut(up["z1"], 4, labels=False))
    for q, sub in up.groupby("q"):
        for h in (1, 2, 3):
            g = sub[sub["pos"] % h == 0]
            res.append({"set": f"up day z1 q{q}", "h": h, "n": g[f"ex{h}"].notna().sum(),
                        "mean_ex_%": 100 * g[f"ex{h}"].mean(), "t_day": tday(g, f"ex{h}")})
    upc = up.dropna(subset=["cl"]).assign(qc=lambda d: pd.qcut(d["cl"], 4, labels=False))
    for q, sub in upc.groupby("qc"):
        for h in (1, 2, 3):
            g = sub[sub["pos"] % h == 0]
            res.append({"set": f"up day close-loc q{q}", "h": h, "n": g[f"ex{h}"].notna().sum(),
                        "mean_ex_%": 100 * g[f"ex{h}"].mean(), "t_day": tday(g, f"ex{h}")})
    r5p = fa[fa["r5"] > 0].dropna(subset=["z5"])
    r5p = r5p.assign(q=pd.qcut(r5p["z5"], 3, labels=False))
    for q, sub in r5p.groupby("q"):
        for h in (1, 3, 5):
            g = sub[sub["pos"] % h == 0]
            res.append({"set": f"5d rise z5 t{q}", "h": h, "n": g[f"ex{h}"].notna().sum(),
                        "mean_ex_%": 100 * g[f"ex{h}"].mean(), "t_day": tday(g, f"ex{h}")})
    out["long-sign excess by set"] = pd.DataFrame(res)
    out["up day: corr z1 vs ex1, ex3"] = pd.Series({"ex1": up[["z1", "ex1"]].corr().iloc[0, 1],
                                                    "ex3": up[["z1", "ex3"]].corr().iloc[0, 1],
                                                    "cl_ex1": upc[["cl", "ex1"]].corr().iloc[0, 1],
                                                    "n": len(up)})
    out["up day z1 bottom-half ex1% by coin"] = (up[up["q"] <= 1].groupby("coin")["ex1"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"] * 100))
    out["up day z1 bottom-half ex1% by year"] = (up[up["q"] <= 1].groupby("year")["ex1"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"] * 100))
    out["fa all-bar ex1% by year"] = fa.groupby("year")["ex1"].agg(["count", "mean"]).assign(mean=lambda d: d["mean"] * 100)
    return out
