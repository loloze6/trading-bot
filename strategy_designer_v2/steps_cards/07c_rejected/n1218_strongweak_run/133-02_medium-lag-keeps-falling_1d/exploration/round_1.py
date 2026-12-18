def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            oc = np.column_stack([b[f"other_close_{k}"].astype(float).values for k in range(1, 12) if f"other_close_{k}" in b])
            n = len(b)
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            for L in (3, 7, 14, 28):
                for h in (3, 7, 14, 28):
                    for t in range(0, n, h):
                        if t - L < 0 or t + h >= n:
                            continue
                        cl = np.log(c[t] / c[t - L])
                        ol = np.log(oc[t] / oc[t - L])
                        om = np.nanmean(ol) if np.isfinite(ol).sum() >= 3 else np.nan
                        fo = np.log(oc[t + h] / oc[t])
                        fom = np.nanmean(fo) if np.isfinite(fo).sum() >= 3 else np.nan
                        fr = c[t + h] / c[t] - 1
                        rows.append(dict(coin=coin, w=w, L=L, h=h, t=t, yr=yr[t],
                                         gap=cl - om, fwd=fr, rel=np.log(1 + fr) - fom, mkt=fom,
                                         tr=b["regime_trend"].iat[t], ag=b["regime_agitation"].iat[t]))
    d = pd.DataFrame(rows).dropna(subset=["gap", "fwd"])
    d["drift"] = d.groupby(["coin", "L", "h"])["fwd"].transform("mean")
    d["unu"] = d["fwd"] - d["drift"]
    out = {}
    # slope tables: unusual and relative on gap, per L,h
    sl = []
    for (L, h), g in d.groupby(["L", "h"]):
        g = g.dropna(subset=["rel"])
        r1 = stats.linregress(g["gap"], g["unu"])
        r2 = stats.linregress(g["gap"], g["rel"])
        lag = g[g.gap < 0]; lead = g[g.gap > 0]
        r3 = stats.linregress(lag["gap"], lag["unu"]); r4 = stats.linregress(lead["gap"], lead["unu"])
        sl.append(dict(L=L, h=h, n=len(g), slope_unu=r1.slope, t_unu=r1.slope / r1.stderr,
                       slope_rel=r2.slope, t_rel=r2.slope / r2.stderr,
                       t_lagside=r3.slope / r3.stderr, t_leadside=r4.slope / r4.stderr))
    out["slopes (positive = carry on)"] = pd.DataFrame(sl).round(3)
    g = d[(d.L == 14) & (d.h == 14)].copy()
    g["q"] = pd.qcut(g["gap"], 5, labels=False)
    out["L14h14 quintiles"] = g.groupby("q").agg(n=("unu", "size"), gap=("gap", "mean"), unu=("unu", "mean"),
                                                 rel=("rel", "mean"), mkt=("mkt", "mean")).round(4)
    def tab(key):
        res = []
        for k, gg in g.groupby(key):
            if len(gg) < 20: continue
            r = stats.linregress(gg["gap"], gg["rel"])
            lag = gg[gg.gap < gg.gap.quantile(0.2)]
            res.append(dict(k=k, n=len(gg), t_rel_slope=r.slope / r.stderr,
                            lagQ_rel=lag["rel"].mean(), lagQ_unu=lag["unu"].mean()))
        return pd.DataFrame(res).round(4)
    out["by trend"] = tab("tr"); out["by agit"] = tab("ag"); out["by year"] = tab("yr"); out["by coin"] = tab("coin")
    return out
