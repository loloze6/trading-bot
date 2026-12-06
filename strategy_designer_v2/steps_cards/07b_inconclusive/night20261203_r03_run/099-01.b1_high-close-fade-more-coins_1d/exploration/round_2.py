def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = (b["high"] - b["low"]).replace(0, np.nan)
            b["cl"] = (b["close"] - b["low"]) / rng
            b["up"] = (b["close"] > b["open"]).astype(int)
            b["f2"] = b["close"].shift(-2) / b["close"] - 1
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["fc"] = b["forecast"]
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            rows.append(b)
    d = pd.concat(rows, ignore_index=True)
    out = {}
    # coin normal drift: mean 2d return on grid over all windows
    allg = d[d["pos"] % 2 == 0].dropna(subset=["f2"])
    drift = allg.groupby("coin")["f2"].mean()
    usual = allg.groupby("coin")["f2"].std()
    out["coin 2d drift and usual move"] = pd.DataFrame(dict(drift=drift, usual=usual))
    g = d[d["rc"] & (d["pos"] % 2 == 0)].dropna(subset=["f2", "cl"]).copy()
    g["unusual"] = g["f2"] - g["coin"].map(drift)
    out["corr raw cl vs |forecast|"] = float(np.corrcoef(g["cl"], g["fc"].abs())[0, 1])
    # terciles within coin-window: raw cl vs |forecast|
    def terc(s):
        return pd.qcut(s.rank(method="first"), 3, labels=[0, 1, 2]) if len(s) >= 3 else pd.Series(np.nan, index=s.index)
    g["t_cl"] = g.groupby(["coin", "win"])["cl"].transform(lambda s: terc(s).astype(float))
    g["t_fc"] = g.groupby(["coin", "win"])["fc"].transform(lambda s: terc(s.abs()).astype(float))
    g["t_glob"] = pd.qcut(g["cl"], 3, labels=False)
    res = {}
    for k in ("t_cl", "t_fc", "t_glob"):
        m = g.groupby(k)["f2"].agg(["mean", "count"])
        mu = g.groupby(k)["unusual"].mean()
        a = g[g[k] == 2]["f2"]; c = g[g[k] == 0]["f2"]
        res[k] = dict(low=m["mean"].get(0), mid=m["mean"].get(1), high=m["mean"].get(2),
                      unus_low=mu.get(0), unus_mid=mu.get(1), unus_high=mu.get(2),
                      n_high=m["count"].get(2),
                      t=stats.ttest_ind(a, c, equal_var=False).statistic)
    out["terciles: raw within coin-window / |forecast| / global"] = pd.DataFrame(res).T
    # top global tercile unusual move t, cases by day
    top = g[g["t_glob"] == 2]
    per_day = top.groupby(top["timestamp"].astype(str).str[:10])["unusual"].sum()
    out["top tercile unusual move (short side = -unusual)"] = pd.Series(dict(
        mean=-top["unusual"].mean(), t_byday=-per_day.mean() / (per_day.std() / np.sqrt(len(per_day))),
        days=len(per_day), mean_total_short=-top["f2"].mean()))
    # up days: tercile within up days
    for nm, sub in (("up", g[g.up == 1]), ("down", g[g.up == 0])):
        q = pd.qcut(sub["cl"], 3, labels=False)
        m = sub.groupby(q)["f2"].mean(); mu = sub.groupby(q)["unusual"].mean()
        out[f"{nm} days terciles"] = pd.DataFrame(dict(f2=m, unusual=mu, n=sub.groupby(q).size()))
    # deciles of raw cl, unusual
    q = pd.qcut(g["cl"], 5, labels=False)
    out["quintiles raw cl unusual"] = pd.DataFrame(dict(unusual=g.groupby(q)["unusual"].mean(), n=g.groupby(q).size(),
                                                        cl_mean=g.groupby(q)["cl"].mean()))
    # by window halves
    g["wn"] = g["win"].str[1:].astype(int)
    g["half"] = np.where(g["wn"] <= 9, "w1-9", "w10-18")
    out["by half, global terciles"] = g.groupby(["half", "t_glob"])["unusual"].agg(["mean", "count"])
    return out
