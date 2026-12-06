def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b["ret1"] = b["close"].shift(-1) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["gain"] = b["pos"] * b["ret1"]
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            # raw signal recompute: day return / std 30
            r = b["close"].pct_change()
            b["z"] = r / r.rolling(30).std()
            for h in [1, 3, 5, 10, 20]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["coin"] = coin; b["win"] = w
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["pos_i"] = np.arange(len(b))
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # coin mean daily return over all windows
    cm = B.groupby("coin")["ret1"].mean()
    B["cmean"] = B["coin"].map(cm)
    R = B[B["inreg"]].copy()
    out["regime bars, share in position"] = pd.Series({
        "bars": len(R), "share pos>0": (R["pos"] > 0).mean(), "mean pos": R["pos"].mean(),
        "mean gain": R["gain"].mean(), "drift part": (R["pos"] * R["cmean"]).mean(),
        "timing part": (R["pos"] * (R["ret1"] - R["cmean"])).mean(),
        "coin ret in regime": R["ret1"].mean(), "coin ret all": B["ret1"].mean()})
    g = R.groupby("coin").agg(n=("gain", "size"), gain=("gain", "mean"), cret=("ret1", "mean"),
                              pos=("pos", "mean"), cmean=("cmean", "first"))
    out["by coin"] = g
    out["by year"] = R.groupby("year").agg(n=("gain", "size"), gain=("gain", "mean"), cret=("ret1", "mean"), pos=("pos", "mean"))
    out["by window"] = R.groupby("win").agg(n=("gain", "size"), gain=("gain", "sum"), cret=("ret1", "mean"))
    # gain by z bucket of signal day (in regime), forward returns, all days in regime
    R2 = R.dropna(subset=["z"]).copy()
    R2["zb"] = pd.cut(R2["z"], [-10, -1.5, -0.75, 0, 0.75, 1.5, 10])
    agg = {}
    for h in [1, 3, 5, 10, 20]:
        agg[f"f{h}"] = (f"f{h}", "mean")
    agg["n"] = ("z", "size")
    out["fwd ret by z bucket (all regime days, overlapping)"] = R2.groupby("zb").agg(**agg)
    # non-overlapping 5-grid, all regime bars: excess 5d return vs z, and vs forecast
    res = {}
    for h in [1, 3, 5, 10, 20]:
        G = B[(B["pos_i"] % h == 0)].copy()
        cmh = G.groupby("coin")[f"f{h}"].mean()
        G["ex"] = G[f"f{h}"] - G["coin"].map(cmh)
        G = G[G["inreg"]].dropna(subset=["ex", "z"])
        sl = stats.linregress(G["z"], G["ex"])
        up = G[G["z"] > 0]; dn = G[G["z"] <= 0]
        res[h] = {"n": len(G), "mean ex": G["ex"].mean(), "t mean ex": G["ex"].mean() / G["ex"].std() * np.sqrt(len(G)),
                  "slope z": sl.slope, "t slope": sl.slope / sl.stderr,
                  "ex up days": up["ex"].mean(), "ex down days": dn["ex"].mean(),
                  "t up-dn": stats.ttest_ind(up["ex"], dn["ex"], equal_var=False).statistic}
    out["grid all regime bars by horizon"] = pd.DataFrame(res).T
    # gain split: days after up z>0 vs other
    R2["zpos"] = R2["z"] > 0
    out["gain by sign of day"] = R2.groupby("zpos").agg(n=("gain", "size"), gain=("gain", "mean"), pos=("pos", "mean"), next=("ret1", "mean"))
    # time since entry into regime
    return out
