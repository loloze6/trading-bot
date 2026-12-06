def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        # drift per horizon: mean non-overlapping return over all windows
        for h in [1, 3, 5, 10]:
            pass
        allret = {h: [] for h in [1, 3, 5, 10]}
        for w, b in wins.items():
            c = b["close"].values
            for h in allret:
                idx = np.arange(0, len(c) - h, h)
                allret[h].extend(list(c[idx + h] / c[idx] - 1))
        drift = {h: np.mean(v) if len(v) else np.nan for h, v in allret.items()}
        sd = {h: np.std(v, ddof=1) if len(v) > 2 else np.nan for h, v in allret.items()}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            o, hi, lo, c = b["open"].values, b["high"].values, b["low"].values, b["close"].values
            rng = hi - lo
            share = np.where(rng > 0, (np.minimum(o, c) - lo) / rng, np.nan)
            shadow_ret = (np.minimum(o, c) - lo) / c
            r1 = pd.Series(c).pct_change()
            swing = r1.rolling(60, min_periods=20).std().values
            rel = shadow_ret / swing
            dayret = c / o - 1
            reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            n = len(c)
            for h in [1, 3, 5, 10]:
                for i in range(0, n - h, h):
                    if not reg.iloc[i] or pd.isna(b["forecast"].iloc[i]):
                        continue
                    ret = c[i + h] / c[i] - 1
                    rows.append(dict(coin=coin, w=w, yr=yr[i], h=h, fc=b["forecast"].iloc[i],
                                     share=share[i], rel=rel[i], dayret=dayret[i],
                                     ex=ret - drift[h], tot=ret, strength=(ret - drift[h]) / sd[h]))
    df = pd.DataFrame(rows)

    def slope_t(d, x="fc", y="ex"):
        d = d[[x, y]].dropna()
        if len(d) < 10 or d[x].std() == 0:
            return pd.Series({"n": len(d), "slope": np.nan, "t": np.nan, "mean_ex": d[y].mean()})
        r = stats.linregress(d[x], d[y])
        return pd.Series({"n": len(d), "slope": r.slope, "t": r.slope / r.stderr, "mean_ex": d[y].mean()})

    out["by_horizon_fc"] = df.groupby("h").apply(slope_t)
    out["by_horizon_relshadow"] = df.groupby("h").apply(lambda d: slope_t(d, "rel"))
    out["by_horizon_share"] = df.groupby("h").apply(lambda d: slope_t(d, "share"))
    d3 = df[df.h == 3].copy()
    out["h3_by_coin"] = d3.groupby("coin").apply(slope_t)
    out["h3_by_year"] = d3.groupby("yr").apply(slope_t)
    out["h3_by_window"] = d3.groupby("w").apply(slope_t)
    d3["fq"] = pd.qcut(d3["fc"].rank(method="first"), 5, labels=False)
    out["h3_fc_quintiles"] = d3.groupby("fq").agg(n=("ex", "size"), fc=("fc", "mean"), share=("share", "mean"),
                                                   ex=("ex", "mean"), tot=("tot", "mean"), strength=("strength", "mean"))
    d3["rq"] = pd.qcut(d3["rel"].rank(method="first"), 5, labels=False)
    out["h3_relshadow_quintiles"] = d3.groupby("rq").agg(n=("ex", "size"), rel=("rel", "mean"),
                                                          ex=("ex", "mean"), tot=("tot", "mean"))
    # interaction with day's own return: hammer close up vs down
    d3["updays"] = d3["dayret"] > 0
    out["h3_by_dayup"] = d3.groupby("updays").apply(slope_t)
    out["h3_mean_ex_all"] = d3["ex"].mean()
    return out
