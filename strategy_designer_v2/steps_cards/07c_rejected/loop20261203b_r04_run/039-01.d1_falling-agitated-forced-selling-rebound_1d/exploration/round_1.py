import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30).std()
            rng = (b["high"] - b["low"]).astype(float)
            loc = ((b["high"] - c) / rng.replace(0, np.nan))
            z = (-r / sd)
            for h in [1, 2, 3, 5, 10]:
                b[f"f{h}"] = c.shift(-h) / c - 1
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "z": z, "loc": loc, "r": r,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "year": pd.to_datetime(b["timestamp"]).dt.year,
                **{f"f{h}": b[f"f{h}"] for h in [1, 2, 3, 5, 10]}})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    # coin drift per horizon over all windows (non-overlapping grid)
    for h in [1, 2, 3, 5, 10]:
        g = d[d["pos"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(drift)
    fa = d[(d.trend == "falling") & (d.agit == "agitated")]
    down = fa[fa.r < 0].dropna(subset=["z", "loc"]).copy()
    down["zq"] = pd.qcut(down.z, 3, labels=["smallfall", "midfall", "bigfall"])
    down["lq"] = pd.qcut(down["loc"], 3, labels=["closehigh", "closemid", "closelow"])
    down["prod"] = down.z * down["loc"]
    down["pq"] = pd.qcut(down["prod"], 5, labels=False)
    out = {}
    def summ(g, col):
        s = g[col].dropna()
        return pd.Series({"n": len(s), "mean%": s.mean()*100,
                          "t": s.mean()/(s.std()/np.sqrt(len(s))) if len(s) > 2 else np.nan})
    out["grid_z_loc_x1"] = down.groupby(["zq", "lq"], observed=True).apply(lambda g: summ(g, "x1")).unstack()
    hs = {}
    for h in [1, 2, 3, 5, 10]:
        g = down[down.pos % h == 0]
        for q, gg in g.groupby("pq"):
            s = summ(gg, f"x{h}")
            hs[(h, q)] = s
        hs[(h, "all")] = summ(g, f"x{h}")
        hs[(h, "allFAdays")] = summ(fa[fa.pos % h == 0], f"x{h}")
    out["prod_quintile_by_h"] = pd.DataFrame(hs).T
    out["top_prod_by_coin_x1"] = down[down.pq >= 3].groupby("coin").apply(lambda g: summ(g, "x1"))
    out["top_prod_by_year_x1"] = down[down.pq >= 3].groupby("year").apply(lambda g: summ(g, "x1"))
    # up days in FA regime and up days generally
    up = fa[fa.r > 0].dropna(subset=["z"]).copy()
    up["uq"] = pd.qcut(-up.z, 3, labels=["smallup", "midup", "bigup"])
    out["FA_up_days_x1"] = up.groupby("uq", observed=True).apply(lambda g: summ(g, "x1"))
    # same pattern outside regime for comparison
    oth = d[(d.r < 0)].dropna(subset=["z", "loc"]).copy()
    oth["prod"] = oth.z * oth["loc"]
    oth["reg"] = oth.trend + "_" + oth.agit
    oth["top"] = oth["prod"] > down["prod"].quantile(0.6)
    out["top_prod_by_regime_x1"] = oth[oth.top].groupby("reg").apply(lambda g: summ(g, "x1"))
    # multi-day fall (3-day return) in FA
    out["n_FA_days"] = len(fa)
    return out
