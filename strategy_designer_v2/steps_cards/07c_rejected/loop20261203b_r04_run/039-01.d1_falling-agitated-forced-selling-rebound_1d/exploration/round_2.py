import pandas as pd, numpy as np

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30).std()
            rng = (b["high"] - b["low"]).astype(float).replace(0, np.nan)
            loc = (b["high"] - c) / rng
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "z": -r / sd, "loc": loc, "r": r, "fc": b["forecast"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "f1": c.shift(-1) / c - 1, "f2": c.shift(-2) / c - 1})
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    for h in [1, 2]:
        g = d[d["pos"] % h == 0]
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(g.groupby("coin")[f"f{h}"].mean())
    d["prod"] = d.z * d["loc"]
    d["reg"] = d.trend + "_" + d.agit

    def slope(g, xcol, ycol):
        g = g.dropna(subset=[xcol, ycol])
        if len(g) < 10:
            return pd.Series({"n": len(g), "days": np.nan, "slope": np.nan, "t_day": np.nan})
        x = g[xcol].values; y = g[ycol].values
        X = np.column_stack([np.ones(len(x)), x])
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtXi = np.linalg.inv(X.T @ X)
        meat = np.zeros((2, 2))
        for _, idx in pd.Series(np.arange(len(g))).groupby(g["day"].values):
            s = (X[idx.values] * e[idx.values][:, None]).sum(0)
            meat += np.outer(s, s)
        V = XtXi @ meat @ XtXi
        return pd.Series({"n": len(g), "days": g["day"].nunique(),
                          "slope": beta[1], "t_day": beta[1] / np.sqrt(V[1, 1])})

    out = {}
    fa = d[(d.reg == "falling_agitated")]
    down = fa[fa.r < 0]
    pos = fa[fa.fc > 0]
    res = {}
    for name, g, xc in [("fc>0: forecast", pos, "fc"), ("fc>0: raw prod", pos, "prod"),
                        ("down: raw prod", down, "prod"), ("down: z alone", down, "z"),
                        ("down: loc alone", down, "loc"), ("all FA: -r (fall)", fa, "z")]:
        res[name] = slope(g, xc, "x1")
    out["FA_slopes_x1"] = pd.DataFrame(res).T
    out["corr_fc_prod_on_fc>0"] = float(pos[["fc", "prod"]].corr().iloc[0, 1])
    out["n_fc>0_FA"] = int(len(pos))
    out["n_down_FA_fc0"] = int(((down.fc <= 0) | down.fc.isna()).sum())
    # fall size alone, by regime: slope of x1 on z among down days
    out["z_slope_by_regime_down"] = d[d.r < 0].groupby("reg").apply(lambda g: slope(g, "z", "x1"))
    # z quintiles in FA down days, mean x1 and t (day-summed)
    dd = down.dropna(subset=["z", "x1"]).copy()
    dd["zq"] = pd.qcut(dd.z, 4, labels=False)
    def mt(g):
        s = g.groupby("day")["x1"].sum()
        nd = g["day"].nunique()
        return pd.Series({"n": len(g), "days": nd, "mean%": g.x1.mean() * 100,
                          "t_day": g.x1.mean() * len(g) / (s.std() * np.sqrt(nd)) if nd > 2 else np.nan})
    out["FA_down_z_quartile_x1"] = dd.groupby("zq").apply(mt)
    dd["lq"] = pd.qcut(dd["loc"], 2, labels=["upperhalf", "lowclose"])
    dd["zh"] = pd.qcut(dd.z, 2, labels=["smallfall", "bigfall"])
    out["FA_down_z2_loc2_x1"] = dd.groupby(["zh", "lq"], observed=True).apply(mt)
    # z quartile in FA down days, by window-year halves and per coin for top quartile
    out["FA_topz_by_coin"] = dd[dd.zq == 3].groupby("coin").apply(mt)
    dd["year"] = dd.day.dt.year
    out["FA_topz_by_year"] = dd[dd.zq >= 2].groupby("year").apply(mt)
    # 2-day horizon, non-overlapping
    d2 = down[down.pos % 2 == 0]
    out["FA_slope_x2_z"] = slope(d2, "z", "x2")
    return out
