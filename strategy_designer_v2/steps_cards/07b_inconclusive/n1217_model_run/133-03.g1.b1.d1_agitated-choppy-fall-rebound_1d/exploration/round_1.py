def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean daily return over all windows
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(c[1:]/c[:-1]-1)
        mu = np.nanmean(np.concatenate(allr)) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c/c.shift(1)-1
            sd60 = r.rolling(60, min_periods=20).std()
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            for h in [1,2,3,5]:
                pass
            fwd = {h: (c.shift(-h)/c-1) for h in [1,2,3,5]}
            df = pd.DataFrame({
                "coin": coin, "win": w, "year": ts.dt.year, "day": ts.dt.floor("D"),
                "r": r, "z": r/sd60, "fc": b["forecast"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "pos": np.arange(n), "mu": mu,
                "f1": fwd[1], "f2": fwd[2], "f3": fwd[3], "f5": fwd[5],
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["e1"] = d["f1"] - d["mu"]
    for h in [2,3,5]:
        d["e%d"%h] = d["f%d"%h] - h*d["mu"]
    def tstat(x):
        x = x.dropna()
        if len(x) < 3: return np.nan
        return x.mean()/(x.std(ddof=1)/np.sqrt(len(x)))
    out = {}
    ca = d[(d.trend=="choppy")&(d.agit=="agitated")]
    down = ca[ca.r<0].dropna(subset=["z","e1"])
    out["n_ca_bars, n_down"] = pd.Series({"ca": len(ca), "down": len(down)})
    # by fall-size quintile (z)
    down = down.copy()
    down["q"] = pd.qcut(down["z"], 5, labels=False)
    out["down_by_zquintile"] = down.groupby("q").agg(z=("z","mean"), n=("e1","size"), e1=("e1","mean"), t1=("e1", tstat))
    out["down_by_coin"] = down.groupby("coin").agg(n=("e1","size"), e1=("e1","mean"), t1=("e1",tstat))
    out["down_by_year"] = down.groupby("year").agg(n=("e1","size"), e1=("e1","mean"), t1=("e1",tstat))
    # up days in ca for comparison
    up = ca[ca.r>0].dropna(subset=["e1"])
    out["ca_up_vs_down_e1"] = pd.DataFrame({"n":[len(up),len(down)],"e1":[up.e1.mean(),down.e1.mean()],"t":[tstat(up.e1),tstat(down.e1)]}, index=["up","down"])
    # horizons, non-overlapping grid per window
    hz = {}
    for h in [1,2,3,5]:
        g = down[down.pos % h == 0]
        x = g["e%d"%h].dropna()
        hz[h] = {"n": len(x), "mean": x.mean(), "t": tstat(x), "per_day": x.mean()/h}
    out["down_horizons_grid"] = pd.DataFrame(hz).T
    # same idea across all regimes: down days by regime
    alld = d[(d.r<0)].dropna(subset=["z","e1"])
    alld["reg"] = alld.trend.astype(str)+" "+alld.agit.astype(str)
    out["down_by_regime"] = alld.groupby("reg").agg(n=("e1","size"), e1=("e1","mean"), t1=("e1",tstat))
    # slope by regime of e1 on z (falls only, z<0 so -z)
    sl = {}
    for reg, g in alld.groupby("reg"):
        if len(g) > 50:
            res = stats.linregress(-g["z"], g["e1"])
            sl[reg] = {"slope": res.slope, "t": res.slope/res.stderr, "n": len(g)}
    out["slope_e1_on_fall_by_regime"] = pd.DataFrame(sl).T
    # brief's own idea: lag-1 autocorr over past 60 days, sign * last move
    return out
