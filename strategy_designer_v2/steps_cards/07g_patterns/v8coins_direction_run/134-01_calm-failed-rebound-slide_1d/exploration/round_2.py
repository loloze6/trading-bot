def explore(data):
    import numpy as np, pandas as pd
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        grid = []
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            grid.append((c.shift(-H) / c - 1).iloc[::H].dropna())
        g = pd.concat(grid); dr = g.mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change(); v = r1.rolling(20).std()
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({"coin": coin, "win": w, "day": ts.dt.floor("D"), "yr": ts.dt.year,
                "z1": r1 / v, "z1lag2": (r1 / v).shift(2),
                "z2": (c / c.shift(2) - 1) / v,
                "z3": (c / c.shift(3) - 1) / v,
                "ex": c.shift(-H) / c - 1 - dr,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values})
            d["i"] = np.arange(len(d))
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)

    def greedy(sub):
        keep = []
        for _, s in sub.groupby(["coin", "win"]):
            last = -10**9
            for idx, i in zip(s.index, s["i"]):
                if i - last >= H: keep.append(idx); last = i
        return sub.loc[keep]

    def stat(sub, col="ex"):
        sub = sub.dropna(subset=[col])
        if len(sub) < 3: return pd.Series({"n": float(len(sub))})
        s = greedy(sub); x = s[col]
        dev = (x - x.mean()).groupby(s["day"]).sum(); nd = len(dev)
        se = np.sqrt((dev**2).sum()) / len(x) * np.sqrt(nd / max(nd - 1, 1))
        return pd.Series({"n": len(x), "days": nd, "mean%": 100 * x.mean(), "t": x.mean() / se, "hit": (x > 0).mean()})

    out = {}
    # baselines: calm grid by trend
    base = D[D.i % H == 0]
    out["calm_grid_baseline_by_trend"] = base[base.agit == "calm"].groupby("trend").apply(stat)
    # slide vs rebound, with Welch difference, calm
    ev = D[(D.z1lag2 <= -2) & (D.agit == "calm")].dropna(subset=["ex", "z2"])
    evg = greedy(ev)
    from scipy import stats
    a = evg[evg.z2 < 0].ex; bb = evg[evg.z2 >= 0].ex
    out["calm_slide_minus_rebound"] = pd.Series({"diff%": 100 * (a.mean() - bb.mean()), "welch_t": stats.ttest_ind(a, bb, equal_var=False).statistic, "n_slide": len(a), "n_reb": len(bb)})
    # looser fall threshold 1.5, calm: slide vs rebound by trend
    ev2 = D[(D.z1lag2 <= -1.5) & (D.agit == "calm")].copy()
    ev2["path"] = np.where(ev2.z2 < 0, "slide", "rebound")
    out["calm_fall1.5_by_trend_path"] = ev2.groupby(["trend", "path"]).apply(stat)
    # correlation of z2 with ex among slides (grading)
    s = greedy(D[(D.z1lag2 <= -1.5) & (D.agit == "calm") & (D.z2 < 0)].dropna(subset=["ex"]))
    out["calm_slide_grading_spearman"] = pd.Series({"rho_z2_ex": stats.spearmanr(s.z2, s.ex).correlation, "p": stats.spearmanr(s.z2, s.ex).pvalue, "n": len(s)})
    # by year halves for the calm slide (z1lag2<=-2)
    ev["path"] = np.where(ev.z2 < 0, "slide", "rebound")
    ev["half"] = np.where(ev.yr <= 2020, "<=2020", ">2020")
    out["calm_sharpfall_by_half_path"] = ev.groupby(["half", "path"]).apply(stat)
    # rising agitated sharp fall rebound, thresholds
    for th in [-1.5, -2.0]:
        out[f"rising_agit_fall_{th}"] = stat(D[(D.z1 <= th) & (D.trend == "rising") & (D.agit == "agitated")]).to_frame().T
    # Saturday effect: daily coin returns by weekday, by half and agitation
    dd = []
    for coin, wins in data["days"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; dd.append(t)
    DD = pd.concat(dd); dt = pd.to_datetime(DD["day"])
    DD["wd"] = dt.dt.weekday; DD["half"] = np.where(dt.dt.year <= 2020, "<=2020", ">2020")
    sat = DD.assign(sat=DD.wd == 5)
    out["sat_vs_rest_by_half"] = sat.groupby(["half", "sat"])["coin_return"].agg(lambda x: f"{100*x.mean():.3f}% t{x.mean()/(x.std()/np.sqrt(x.count())):.2f} n{x.count()}")
    return out
