def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=20).std()
            sd60 = r1.rolling(60, min_periods=40).std()
            z = r1 / sd.shift(1)
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(n),
                "z": z, "zlag2": z.shift(2),
                "slide2": c / c.shift(2) - 1,
                "slide2z": (c / c.shift(2) - 1) / sd.shift(3),
                "ret10z": (c / c.shift(10) - 1) / (sd * np.sqrt(10)),
                "volratio": sd / sd60,
                "fwd20": c.shift(-20) / c - 1,
                "fwd1": c.shift(-1) / c - 1,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "alloc": b["postRebalance_current_allocation"].astype(float).values,
                "wd": ts.dt.weekday.values, "yr": ts.dt.year.values,
                "day": ts.dt.floor("D").values,
            })
            df["g20"] = (np.arange(n) % 20 == 0)
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    G0 = D[D.g20 & D.fwd20.notna()]
    drift = G0.groupby("coin").fwd20.mean()
    D["ex20"] = D.fwd20 - D.coin.map(drift)
    d1 = D[D.fwd1.notna()].groupby("coin").fwd1.mean()
    D["ex1"] = D.fwd1 - D.coin.map(d1)
    out = {}
    def tday(s, days):
        x = pd.Series(s.values, index=days).groupby(level=0).sum()
        if len(x) < 3 or x.std() == 0: return np.nan
        return s.mean() / (x.std(ddof=1) * np.sqrt(len(x)) / len(s))
    def summ(sub, col="ex20"):
        sub = sub[sub[col].notna()]
        return pd.Series({"n": len(sub), "mean": sub[col].mean(), "t": tday(sub[col], sub["day"]) if len(sub) > 2 else np.nan, "days": sub["day"].nunique()})
    G = D[D.g20 & D.ex20.notna()].copy()
    out["agit_all_grid"] = G.groupby("agit").apply(summ).round(4)
    out["calm_by_year"] = G[G.agit == "calm"].groupby("yr").apply(summ).round(4)
    out["calm_by_coin"] = G[G.agit == "calm"].groupby("coin").apply(summ).round(4)
    # vol compression grading within calm and agitated, grid
    G["vr"] = pd.qcut(G.volratio, 4, duplicates="drop")
    out["volratio_quart_by_agit"] = G[G.agit != "unknown"].groupby(["agit", "vr"]).apply(summ).round(4)
    # calm: sharp fall slid vs bounced, Welch; and 2-day slide without sharp fall
    C = D[(D.agit == "calm") & D.ex20.notna()].copy()
    C["cell"] = C.pos // 20
    def first(sub):
        return sub.sort_values("pos").groupby(["coin", "win", "cell"]).head(1)
    sl = first(C[(C.zlag2 <= -2) & (C.slide2 < 0)])
    bo = first(C[(C.zlag2 <= -2) & (C.slide2 >= 0)])
    ns = first(C[(C.zlag2 > -1) & (C.slide2z <= -1.5)])
    base = C[C.g20]
    tab = pd.DataFrame({k: summ(v) for k, v in {"slid": sl, "bounced": bo, "slide_no_sharp": ns, "calm_grid_all": base}.items()}).T
    tab["welch_t_vs_base"] = [stats.ttest_ind(v.ex20, base.ex20, equal_var=False).statistic for v in [sl, bo, ns, base]]
    out["calm_situations"] = tab.round(4)
    # graded: in calm, ex20 on slide2z and on zlag2 for sharp-fall cases (first per cell)
    A = first(C[C.zlag2 <= -2])
    def reg(x, y):
        m = x.notna() & y.notna()
        r = stats.linregress(x[m], y[m]); return pd.Series({"n": m.sum(), "slope": r.slope, "t": r.slope / r.stderr})
    out["calm_sharp_reg"] = pd.DataFrame({"on_slide2z": reg(A.slide2z, A.ex20), "on_zlag2": reg(A.zlag2, A.ex20)}).T.round(4)
    # calm grid: ex20 regressed on ret10z (graded momentum in calm)
    out["calm_grid_reg"] = pd.DataFrame({"ret10z": reg(base.ret10z, base.ex20), "volratio": reg(base.volratio, base.ex20)}).T.round(4)
    # weekday, next-day excess by agitation (all bars, 1-day non-overlapping)
    out["weekday_ex1_by_agit"] = D[D.agit != "unknown"].groupby(["agit", "wd"]).apply(lambda s: summ(s, "ex1")).round(5)
    # book: position bars gains by agitation x trend
    P = D[(D.alloc != 0) & D.fwd1.notna()].copy()
    P["g"] = P.alloc * P.fwd1
    out["book_gain_by_trend"] = P.groupby("trend").apply(lambda s: pd.Series({"n": len(s), "mean_g": s.g.mean(), "t": s.g.mean() / (s.g.std() / np.sqrt(len(s)))})).round(5)
    return out
