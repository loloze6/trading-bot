def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        # coin drift per horizon on non-overlapping grid
        for h in (1, 2, 3, 5):
            vals = []
            for w, b in ws.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    vals.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(vals) if vals else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; op = b["open"]
            r1 = c / c.shift(1) - 1
            rng = (hi - lo) / c.shift(1)
            mr = rng.shift(1).rolling(20, min_periods=20).mean()
            mult = rng / mr
            loc = (c - lo) / (hi - lo)
            r5past = c / c.shift(5) - 1
            d = pd.DataFrame({
                "coin": coin, "win": w, "year": pd.to_datetime(b["timestamp"]).dt.year,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "r1": r1, "mult": mult, "loc": loc, "r5past": r5past,
                "fa": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated"),
                "fc": b["forecast"],
            })
            for h in (1, 2, 3, 5):
                d[f"f{h}"] = c.shift(-h) / c - 1 - drift[(coin, h)]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D.dropna(subset=["r1", "mult"])
    out = {}
    def summ(g, h):
        x = g[f"f{h}"].dropna()
        if len(x) < 3: return pd.Series({"n": len(x)})
        dm = g.dropna(subset=[f"f{h}"]).groupby("day")[f"f{h}"].sum()
        t = x.mean() / (dm.std(ddof=1) / np.sqrt(len(dm))) * len(dm) / len(x)
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t_day": t, "hit": (x > 0).mean()})
    fa = D[D.fa]
    down = fa[fa.r1 < 0].copy()
    out["fa_down_count"] = len(down)
    down["fallq"] = pd.qcut(-down.r1, 3, labels=["small", "mid", "large"])
    down["widq"] = pd.qcut(down.mult, 3, labels=["narrow", "mid", "wide"])
    down["locq"] = pd.qcut(down["loc"], 3, labels=["nearlow", "mid", "nearhigh"])
    for h in (1, 2, 3, 5):
        out[f"fall_x_width_h{h}"] = down.groupby(["fallq", "widq"], observed=True).apply(lambda g: summ(g, h)).unstack().round(3) if False else down.groupby(["fallq", "widq"], observed=True).apply(lambda g: summ(g, h)).round(3)
    for h in (1, 3, 5):
        out[f"large_fall_loc_h{h}"] = down[down.fallq == "large"].groupby("locq", observed=True).apply(lambda g: summ(g, h)).round(3)
    out["all_fa_down_by_coin_h1"] = down.groupby("coin").apply(lambda g: summ(g, 1)).round(3)
    out["all_fa_down_by_year_h1"] = down.groupby("year").apply(lambda g: summ(g, 1)).round(3)
    up = fa[fa.r1 > 0].copy()
    up["widq"] = pd.qcut(up.mult, 3, labels=["narrow", "mid", "wide"])
    for h in (1, 3):
        out[f"fa_up_by_width_h{h}"] = up.groupby("widq", observed=True).apply(lambda g: summ(g, h)).round(3)
    # outside regime: large wide falls
    nf = D[~D.fa & (D.r1 < 0)].copy()
    nf["fallq"] = pd.qcut(-nf.r1, 3, labels=["small", "mid", "large"])
    nf["widq"] = pd.qcut(nf.mult, 3, labels=["narrow", "mid", "wide"])
    out["nonFA_fall_x_width_h1"] = nf.groupby(["fallq", "widq"], observed=True).apply(lambda g: summ(g, 1)).round(3)
    # correlation of r1 with next day in regime, by width tercile
    fa2 = fa.copy(); fa2["widq"] = pd.qcut(fa2.mult, 3, labels=["narrow", "mid", "wide"])
    out["fa_r1_vs_next_corr_by_width"] = fa2.groupby("widq", observed=True).apply(lambda g: pd.Series({"n": len(g), "corr": g[["r1", "f1"]].dropna().corr().iloc[0, 1]})).round(3)
    return out
