def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["cl"] = (b["close"] - b["low"]) / rng
            r1 = b["close"].pct_change()
            b["r1"] = r1
            b["sd20"] = r1.rolling(20, min_periods=10).std().shift(1)
            b["zr"] = r1 / b["sd20"]
            b["rngz"] = (rng / b["close"]) / (r1.abs().rolling(20, min_periods=10).mean().shift(1))
            b["clz"] = b["cl"].rolling(60, min_periods=20).apply(lambda v: (v[-1]-np.nanmean(v))/np.nanstd(v, ddof=1) if np.nanstd(v)>0 else np.nan, raw=True)
            b["size"] = -b["forecast"]
            b["f2"] = b["close"].shift(-2) / b["close"] - 1
            b["pos"] = np.arange(len(b))
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["coin"] = coin; b["win"] = w
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b[["coin","win","pos","cl","clz","size","r1","zr","rngz","rc","f2","day"]])
    df = pd.concat(rows, ignore_index=True)
    g = df[df["pos"] % 2 == 0].groupby("coin")["f2"].mean()
    df["x2"] = df["f2"] - df["coin"].map(g)
    s = df[df["rc"] & (df["pos"] % 2 == 0)].dropna(subset=["cl","x2"]).copy()
    out = {}
    def reg(xcol, d):
        d = d.dropna(subset=[xcol, "x2"])
        sl = stats.linregress(d[xcol], d["x2"])
        return f"slope {sl.slope:.5f} t={sl.slope/sl.stderr:.2f} n={len(d)} corr={sl.rvalue:.3f}"
    out["x2 on raw cl"] = reg("cl", s)
    out["x2 on standardised cl (60)"] = reg("clz", s)
    out["x2 on recorded size (-forecast)"] = reg("size", s)
    out["share size==0"] = float((s["size"].dropna() == 0).mean())
    out["x2 on size, size>0 only"] = reg("size", s[s["size"] > 0])
    out["x2 on cl, up days only"] = reg("cl", s[s["r1"] > 0])
    out["x2 on zr, up days only"] = reg("zr", s[s["r1"] > 0])
    s["up_push"] = s["cl"] * s["zr"].clip(lower=0)
    out["x2 on cl*max(zr,0), up days"] = reg("up_push", s[s["r1"] > 0])
    # top quintile of cl: day-clustered t of excess
    s["q"] = pd.qcut(s["cl"], 5, labels=False)
    for q in [0, 4]:
        d = s[s["q"] == q].groupby("day")["x2"].sum()
        n = s[s["q"] == q]
        out[f"cl quintile {q}: mean x2, day-t, days"] = f"{n['x2'].mean():.4f} t={d.mean()/(d.std(ddof=1)/np.sqrt(len(d)))*len(d)/len(n)*len(n)/len(d):.2f} days={len(d)}"
    # top quintile by window
    out["cl top quintile x2 by window"] = s[s["q"] == 4].groupby("win")["x2"].agg(["mean","count"])
    out["cl bottom quintile x2 by window"] = s[s["q"] == 0].groupby("win")["x2"].agg(["mean","count"])
    # top vs middle (q2-3) welch
    a = s[s["q"] == 4]["x2"]; b2 = s[s["q"].isin([1,2,3])]["x2"]
    tt = stats.ttest_ind(a, b2, equal_var=False)
    out["top quintile minus middle three, welch t"] = f"{a.mean()-b2.mean():.4f} t={tt.statistic:.2f}"
    # wide days: range vs usual
    s["rq"] = pd.qcut(s["rngz"], 3, labels=["narrow","mid","wide"])
    out["x2 by range tercile x cl quintile"] = s.pivot_table(index="q", columns="rq", values="x2", aggfunc="mean")
    out["n by range tercile x cl quintile"] = s.pivot_table(index="q", columns="rq", values="x2", aggfunc="count")
    out["x2 on cl, wide days"] = reg("cl", s[s["rq"] == "wide"])
    out["x2 on cl, narrow days"] = reg("cl", s[s["rq"] == "narrow"])
    return out
