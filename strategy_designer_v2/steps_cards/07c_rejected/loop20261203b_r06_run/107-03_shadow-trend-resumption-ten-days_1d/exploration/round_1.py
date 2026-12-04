def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 2, 3, 5, 10, 20]
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"])
            b["mr"] = rng.rolling(20, min_periods=20).mean()
            lo_body = np.minimum(b["open"], b["close"])
            hi_body = np.maximum(b["open"], b["close"])
            b["ls"] = (lo_body - b["low"]) / b["mr"]
            b["us"] = (b["high"] - hi_body) / b["mr"]
            b["clv"] = ((b["close"] - b["low"]) / rng.replace(0, np.nan))
            b["dret"] = b["close"] / b["open"] - 1
            b["r5back"] = b["close"] / b["close"].shift(5) - 1
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            for h in H:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            rows.append(b[["coin","win","pos","year","inreg","ls","us","clv","dret","r5back"] + [f"f{h}" for h in H]])
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per h on grid of all bars
    summ = []
    for h in H:
        g = d[(d["pos"] % h == 0)].dropna(subset=[f"f{h}"])
        drift = g.groupby("coin")[f"f{h}"].mean()
        gi = g[g["inreg"]].dropna(subset=["ls"]).copy()
        gi["ex"] = gi[f"f{h}"] - gi["coin"].map(drift)
        sl = stats.linregress(gi["ls"], gi["ex"])
        t = sl.slope / sl.stderr
        q = pd.qcut(gi["ls"].rank(method="first"), 3, labels=["lo","mid","hi"])
        m = gi.groupby(q)["ex"].mean()
        sl2 = stats.linregress(gi["us"].fillna(0), gi["ex"])
        sl3 = stats.linregress(gi["clv"].fillna(0.5), gi["ex"])
        sl4 = stats.linregress(gi["dret"], gi["ex"])
        summ.append(dict(h=h, n=len(gi), mean_ex=gi["ex"].mean(), t_mean=gi["ex"].mean()/(gi["ex"].std()/np.sqrt(len(gi))),
                         t_ls=t, ex_lo=m["lo"], ex_mid=m["mid"], ex_hi=m["hi"],
                         t_us=sl2.slope/sl2.stderr, t_clv=sl3.slope/sl3.stderr, t_dret=sl4.slope/sl4.stderr))
    out["by_h"] = pd.DataFrame(summ).round(4)
    h = 10
    g = d[(d["pos"] % h == 0)].dropna(subset=[f"f{h}"])
    drift = g.groupby("coin")[f"f{h}"].mean()
    gi = g[g["inreg"]].dropna(subset=["ls"]).copy()
    gi["ex"] = gi[f"f{h}"] - gi["coin"].map(drift)
    def tslope(x):
        if len(x) < 8: return np.nan
        s = stats.linregress(x["ls"], x["ex"]); return s.slope / s.stderr
    out["coin_h10"] = gi.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x), mean_ex=x["ex"].mean(), t_ls=tslope(x)))).round(4)
    out["year_h10"] = gi.groupby("year").apply(lambda x: pd.Series(dict(n=len(x), mean_ex=x["ex"].mean(), t_ls=tslope(x)))).round(4)
    gi["ls_q"] = pd.qcut(gi["ls"].rank(method="first"), 5, labels=False)
    out["ls_quint_h10"] = gi.groupby("ls_q").agg(n=("ex","size"), ls=("ls","mean"), ex=("ex","mean"), clv=("clv","mean")).round(4)
    # every bar (overlapping) for daily-level picture at h=3: shadow conditional on prior 5d run
    h = 3
    g = d[(d["pos"] % h == 0) & d["inreg"]].dropna(subset=[f"f{h}","ls","r5back"]).copy()
    dr = d[(d["pos"] % h == 0)].dropna(subset=[f"f{h}"]).groupby("coin")[f"f{h}"].mean()
    g["ex"] = g[f"f{h}"] - g["coin"].map(dr)
    g["up_run"] = np.where(g["r5back"] > 0, "after_rise", "after_fall")
    out["h3_by_prior5d"] = g.groupby("up_run").apply(lambda x: pd.Series(dict(n=len(x), mean_ex=x["ex"].mean(), t_ls=tslope(x)))).round(4)
    out["share_inreg_bars"] = float(d["inreg"].mean())
    return out
