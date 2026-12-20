def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for H in (10, 20):
            g = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(b) - H, H):
                    g.append(c[i + H] / c[i] - 1)
            drift[(coin, H)] = np.mean(g) if g else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            r = pd.Series(c).pct_change()
            sig = r.rolling(20).std().shift(1)  # usual move before the fall day
            n = len(b)
            for i in range(25, n):
                j = i - 2  # fall day
                if np.isnan(sig.iloc[j]) or sig.iloc[j] == 0: continue
                fd = -r.iloc[j] / sig.iloc[j]
                if fd < 2: continue
                slide = (c[j] - c[i]) / c[j] / sig.iloc[j]
                prior = c[j] / c[j - 60] - 1 if j >= 60 else np.nan
                reg = f"{b['regime_trend'].iloc[i]} {b['regime_agitation'].iloc[i]}"
                rec = dict(coin=coin, w=w, i=i, fd=fd, slide=slide, prior=prior, reg=reg,
                           day=pd.Timestamp(b["timestamp"].iloc[i]).floor("D"))
                for H in (5, 10, 20):
                    if i + H < n:
                        rec[f"ex{H}"] = -(c[i + H] / c[i] - 1 - (drift.get((coin, H), 0) if H != 5 else 0))
                rows.append(rec)
    cs = pd.DataFrame(rows)
    # dedupe: one event per fall day (i unique per coin,window already)
    def tday(s, d):
        m = s.notna(); s = s[m]; d = d[m]
        if len(s) < 3: return np.nan
        g = pd.DataFrame({"x": s - s.mean(), "d": d}).groupby("d")["x"].sum()
        D = len(g)
        se = np.sqrt((g ** 2).sum() * D / (D - 1)) / len(s)
        return s.mean() / se
    def summ(s):
        return pd.Series({"n": len(s), "days": s["day"].nunique(),
                          "ex10": s["ex10"].mean(), "t10": tday(s["ex10"], s["day"]),
                          "ex20": s["ex20"].mean(), "t20": tday(s["ex20"], s["day"])})
    cs["kind"] = np.where(cs["slide"] > 0, "slide", "rebound")
    out["by_regime_kind"] = cs.groupby(["reg", "kind"]).apply(summ)
    fc = cs[cs["reg"] == "falling calm"].copy()
    sl = fc[fc["kind"] == "slide"].copy()
    if len(sl) >= 6:
        sl["sq"] = pd.qcut(sl["slide"].rank(method="first"), 3, labels=False)
        out["fallingcalm_slide_by_slide_tercile"] = sl.groupby("sq").apply(lambda s: pd.concat([summ(s), pd.Series({"lo": s["slide"].min(), "hi": s["slide"].max()})]))
        sl["fq"] = pd.qcut(sl["fd"].rank(method="first"), 3, labels=False)
        out["fallingcalm_slide_by_fall_tercile"] = sl.groupby("fq").apply(lambda s: pd.concat([summ(s), pd.Series({"lo": s["fd"].min(), "hi": s["fd"].max()})]))
        s2 = sl.dropna(subset=["prior"])
        s2 = s2.assign(pq=pd.qcut(s2["prior"].rank(method="first"), 3, labels=False))
        out["fallingcalm_slide_by_prior_tercile"] = s2.groupby("pq").apply(lambda s: pd.concat([summ(s), pd.Series({"lo": s["prior"].min(), "hi": s["prior"].max()})]))
        out["fallingcalm_slide_spearman"] = sl[["ex10", "ex20", "slide", "fd", "prior"]].corr(method="spearman")[["ex10", "ex20"]]
        out["fallingcalm_slide_by_coin"] = sl.groupby("coin").apply(summ)
        out["fallingcalm_slide_by_window"] = sl.groupby("w").apply(summ)
    # calm (any trend) slides
    cal = cs[cs["reg"].str.endswith("calm") & (cs["kind"] == "slide")]
    out["calm_any_trend_slide"] = summ(cal)
    return out
