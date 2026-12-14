def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            d = pd.DataFrame({"coin": coin, "win": w})
            d["ts"] = pd.to_datetime(b["timestamp"])
            d["r"] = r
            d["z1"] = r / sd30
            d["rng"] = ((b["high"] - b["low"]) / c.shift(1)).astype(float) / sd30
            d["lowdip"] = ((b["low"] / c.shift(1) - 1)).astype(float) / sd30
            dn = (r < 0).astype(int)
            d["run"] = dn.groupby((dn != dn.shift()).cumsum()).cumsum() * dn
            d["z2"] = (c / c.shift(2) - 1) / (sd30 * np.sqrt(2))
            d["f1"] = c.shift(-1) / c - 1
            d["f2"] = c.shift(-2) / c - 1
            d["pos"] = np.arange(len(b))
            d["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in (1, 2):
        dr = D[D.pos % h == 0].groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"] = D[f"f{h}"] - D.coin.map(dr)
    R = D[D.inreg].dropna(subset=["x1", "z1"]).copy()
    R["y"] = R.ts.dt.year
    R["wd"] = R.ts.dt.weekday
    def tt(s):
        return pd.Series({"n": len(s), "mean": s.mean(), "t": s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 else np.nan})
    # deep falls: z1 bottom quintile by coin and year
    thr = R.z1.quantile(0.2)
    deep = R[R.z1 <= thr]
    out["deep fall x1 by coin"] = deep.groupby("coin").x1.apply(tt).unstack()
    out["deep fall x1 by year"] = deep.groupby("y").x1.apply(tt).unstack()
    out["deep fall x2 (grid 2)"] = tt(R[(R.z1 <= thr) & (R.pos % 2 == 0)].x2.dropna())
    # falls only: deciles of z1 -> x1
    F = R[R.z1 < 0].copy()
    F["b"] = pd.qcut(F.z1, 5, labels=False)
    out["falls quintile z1 -> x1"] = F.groupby("b").apply(lambda g: pd.concat([pd.Series({"lo": g.z1.min(), "hi": g.z1.max()}), tt(g.x1)]))
    # rises only (asymmetry)
    U = R[R.z1 > 0].copy()
    U["b"] = pd.qcut(U.z1, 4, labels=False)
    out["rises quartile z1 -> x1"] = U.groupby("b").apply(lambda g: pd.concat([pd.Series({"lo": g.z1.min(), "hi": g.z1.max()}), tt(g.x1)]))
    # intraday low dip scaled (falls)
    for v in ("lowdip", "rng", "z2"):
        S = R.dropna(subset=[v]).copy()
        S["b"] = pd.qcut(S[v], 4, labels=False, duplicates="drop")
        out[f"{v} quartile -> x1"] = S.groupby("b").apply(lambda g: pd.concat([pd.Series({"lo": g[v].min(), "hi": g[v].max()}), tt(g.x1)]))
    out["down run length -> x1"] = R.groupby(R.run.clip(upper=4)).x1.apply(tt).unstack()
    # weekday consistency
    out["Fri x1 by coin"] = R[R.wd == 4].groupby("coin").x1.apply(tt).unstack()
    out["Sat x1 by coin"] = R[R.wd == 5].groupby("coin").x1.apply(tt).unstack()
    out["Fri-Sat x1 by year"] = R[R.wd.isin([4, 5])].groupby(["y", "wd"]).x1.mean().unstack()
    # outside regime: deep z1 falls -> x1 (for contrast)
    O = D[~D.inreg].dropna(subset=["x1", "z1"])
    O = O.assign(b=pd.qcut(O.z1, 5, labels=False))
    out["outside regime z1 quintile -> x1"] = O.groupby("b").apply(lambda g: pd.concat([pd.Series({"lo": g.z1.min(), "hi": g.z1.max()}), tt(g.x1)]))
    return out
