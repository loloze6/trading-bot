def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            allret.append(b["close"].pct_change())
        mu = pd.concat(allret).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd = r.rolling(30).std().shift(1)
            z = r / sd
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            clv = (c - b["low"]) / rng
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            d = pd.DataFrame({"coin": coin, "win": w, "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "z": z, "r": r, "clv": clv, "fa": fa, "fc": b["forecast"],
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"), "mu": mu})
            for h in [1, 2, 3, 5]:
                d[f"f{h}"] = c.shift(-h) / c - 1 - h * mu
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    S = D[(D.fa) & (D.r < 0) & D.z.notna() & D.f1.notna()].copy()
    S["fall"] = -S.z
    out = {}
    def summ(g):
        n = len(g)
        if n < 5:
            return pd.Series({"n": n})
        sl = stats.linregress(g.fall, g.f1) if g.fall.std() > 0 else None
        return pd.Series({"n": n, "mean_f1_%": g.f1.mean()*100,
                          "t_mean": g.f1.mean()/(g.f1.std()/np.sqrt(n)),
                          "slope_bps": sl.slope*1e4 if sl else np.nan,
                          "slope_t": sl.slope/sl.stderr if sl else np.nan})
    out["all"] = summ(S).to_frame().T
    S["bin"] = pd.qcut(S.fall, 5, labels=False)
    out["by_fall_quintile"] = S.groupby("bin").apply(lambda g: pd.Series({
        "n": len(g), "fall_mean": g.fall.mean(),
        **{f"f{h}_%": g[f"f{h}"].mean()*100 for h in [1,2,3,5]},
        "t_f1": g.f1.mean()/(g.f1.std()/np.sqrt(len(g)))}))
    out["by_coin"] = S.groupby("coin").apply(summ)
    out["by_window"] = S.groupby("win").apply(summ)
    out["by_year"] = S.groupby("year").apply(summ)
    S["clvbin"] = pd.cut(S.clv, [-0.01, 0.25, 0.5, 0.75, 1.01])
    out["by_close_location"] = S.groupby("clvbin").apply(summ)
    # horizons slope
    hs = []
    for h in [1, 2, 3, 5]:
        g = S[S[f"f{h}"].notna()]
        sl = stats.linregress(g.fall, g[f"f{h}"])
        hs.append({"h": h, "n": len(g), "mean_%": g[f"f{h}"].mean()*100, "slope_bps": sl.slope*1e4, "t": sl.slope/sl.stderr})
    out["horizons"] = pd.DataFrame(hs)
    # calm/other regimes comparison
    O = D[(~D.fa) & (D.r < 0) & D.z.notna() & D.f1.notna()].copy(); O["fall"] = -O.z
    out["outside_regime"] = summ(O).to_frame().T
    # big falls only (z<-1.5)
    out["big_falls"] = summ(S[S.fall > 1.5]).to_frame().T
    out["n_fa_days_all"] = int(D.fa.sum())
    return out
