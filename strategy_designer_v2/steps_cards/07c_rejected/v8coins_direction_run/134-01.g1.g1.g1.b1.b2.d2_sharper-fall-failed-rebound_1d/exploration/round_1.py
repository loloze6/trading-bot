def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in (3, 5, 10, 20):
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in ws.items():
            c = df["close"].values.astype(float)
            r = np.r_[np.nan, c[1:] / c[:-1] - 1]
            sd = pd.Series(r).rolling(20, min_periods=15).std().values
            n = len(c)
            for i in range(0, n):
                if i < 23:
                    continue
                rows.append(dict(coin=coin, w=w, i=i, n=n,
                                 tr=df["regime_trend"].iloc[i], ag=df["regime_agitation"].iloc[i],
                                 z_fall=r[i - 2] / sd[i - 2] if sd[i - 2] > 0 else np.nan,
                                 slide=(c[i] / c[i - 2] - 1) / sd[i - 2] if sd[i - 2] > 0 else np.nan,
                                 **{f"f{h}": (c[i + h] / c[i] - 1) if i + h < n else np.nan for h in (3, 5, 10, 20)}))
    d = pd.DataFrame(rows)
    for h in (3, 5, 10, 20):
        d[f"u{h}"] = d[f"f{h}"] - d["coin"].map(lambda x: drift[(x, h)])
    d["fc"] = (d.tr == "falling") & (d.ag == "calm")
    out = {}

    def summ(sub, h):
        sub = sub[(sub.i % h == 0)].dropna(subset=[f"u{h}"])
        u = -sub[f"u{h}"]  # short-signed
        t = u.mean() / (u.std() / np.sqrt(len(u))) if len(u) > 2 else np.nan
        return pd.Series(dict(n=len(u), short_unusual=u.mean(), t=t, short_total=-sub[f"f{h}"].mean()))

    res = {}
    for h in (3, 5, 10, 20):
        fc = d[d.fc]
        res[("fc_all", h)] = summ(fc, h)
        res[("fc_sharpfall_failed", h)] = summ(fc[(fc.z_fall < -1) & (fc.slide < 0)], h)
        res[("fc_sharpfall_rebound", h)] = summ(fc[(fc.z_fall < -1) & (fc.slide >= 0)], h)
        res[("fc_nofall_slide", h)] = summ(fc[(fc.z_fall >= 0) & (fc.slide < -1)], h)
        res[("fc_anyfall_failed", h)] = summ(fc[(fc.z_fall < 0) & (fc.slide < 0)], h)
        oth = d[(~d.fc) & (d.ag == "calm")]
        res[("othercalm_sharpfall_failed", h)] = summ(oth[(oth.z_fall < -1) & (oth.slide < 0)], h)
        ag = d[d.ag == "agitated"]
        res[("agitated_sharpfall_failed", h)] = summ(ag[(ag.z_fall < -1) & (ag.slide < 0)], h)
    out["groups"] = pd.DataFrame(res).T

    # grading within fc failed falls, 10d grid
    fc = d[d.fc & (d.z_fall < 0) & (d.slide < 0)]
    g = fc[fc.i % 10 == 0].dropna(subset=["u10"])
    g = g.assign(s=-g.u10)
    out["fc_failed_by_zfall_q"] = g.groupby(pd.qcut(g.z_fall, 4, duplicates="drop"))["s"].agg(["count", "mean"])
    out["fc_failed_by_slide_q"] = g.groupby(pd.qcut(g.slide, 4, duplicates="drop"))["s"].agg(["count", "mean"])
    out["fc_failed_by_coin"] = g.groupby("coin")["s"].agg(["count", "mean"])
    out["fc_failed_by_window"] = g.groupby("w")["s"].agg(["count", "mean"])
    for col in ("z_fall", "slide"):
        sl = stats.linregress(-g[col], g.s)
        out[f"slope_s_on_neg_{col}"] = f"slope {sl.slope:.4f} t {sl.slope/sl.stderr:.2f} n {len(g)}"
    # all fc bars: slide grading regardless of fall
    a = d[d.fc & (d.i % 10 == 0)].dropna(subset=["u10", "slide"])
    a = a.assign(s=-a.u10)
    out["fc_all_by_slide_q"] = a.groupby(pd.qcut(a.slide, 5, duplicates="drop"))["s"].agg(["count", "mean"])
    out["fc_all_by_zfall_q"] = a.groupby(pd.qcut(a.z_fall, 5, duplicates="drop"))["s"].agg(["count", "mean"])
    return out
