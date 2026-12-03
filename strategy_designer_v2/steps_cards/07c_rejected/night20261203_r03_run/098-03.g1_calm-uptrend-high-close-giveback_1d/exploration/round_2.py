def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    drift = {}
    for coin, wins in bars.items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - 2, 2)
            allr += list(c[idx + 2] / c[idx] - 1)
        drift[coin] = np.mean(allr)
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]
            rng = hi - lo
            clv = ((c - lo) / rng).where(rng > 0, 0.5)
            z = (clv - clv.rolling(60, min_periods=20).mean()) / clv.rolling(60, min_periods=20).std()
            r1 = c.pct_change()
            sc = r1 / r1.rolling(20, min_periods=10).std()
            r5 = c / c.shift(5) - 1
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            fc = b["forecast"]
            for phase in (0, 1):
                for i in range(phase, len(b) - 2, 2):
                    if not rc.iloc[i]:
                        continue
                    fr = c.iloc[i + 2] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, ph=phase, day=b["timestamp"].iloc[i],
                                     clv=clv.iloc[i], z=z.iloc[i], fc=fc.iloc[i], sc=sc.iloc[i],
                                     r5=r5.iloc[i], ex=fr - drift[coin], tot=fr))
    d = pd.DataFrame(rows)
    def clt(g, x):
        g = g.dropna(subset=[x, "ex"])
        X = g[x] - g[x].mean(); y = g["ex"] - g["ex"].mean()
        b = (X * y).sum() / (X * X).sum()
        e = y - b * X
        s = (X * e).groupby(g["day"]).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / (G - 1)) / (X * X).sum()
        return pd.Series({"n": len(g), "days": G, "slope": b, "t_day": b / se})
    res = []
    for ph in (0, 1):
        g = d[d.ph == ph]
        for x in ("clv", "z", "fc", "sc", "r5"):
            r = clt(g, x); r["ph"] = ph; r["var"] = x; res.append(r)
    out["slope_t_by_var_phase"] = pd.DataFrame(res)
    g0 = d[d.ph == 0].dropna(subset=["clv", "z"])
    out["corr_clv_z_fc"] = g0[["clv", "z", "fc", "sc", "r5"]].corr(method="spearman")
    def summ(g):
        n = len(g); m = g["ex"].mean(); s = g["ex"].std()
        return pd.Series({"n": n, "mean_ex_pct": 100 * m, "t": m / (s / np.sqrt(n)), "mean_tot_pct": 100 * g["tot"].mean()})
    for ph in (0, 1):
        g = d[d.ph == ph].dropna(subset=["clv"])
        bins = pd.cut(g["clv"], [-0.01, 0.2, 0.4, 0.6, 0.8, 0.9, 1.01])
        out[f"ph{ph}_clv_bins"] = g.groupby(bins).apply(summ)
    g = d.dropna(subset=["clv", "z"])
    g = g.assign(zq=pd.qcut(g["z"].rank(method="first"), 5, labels=False),
                 cq=pd.qcut(g["clv"].rank(method="first"), 5, labels=False))
    out["both_phases_z_quintile"] = g.groupby("zq").apply(summ)
    out["both_phases_clvq_x_zq_mean_ex"] = g.pivot_table(index="cq", columns="zq", values="ex", aggfunc="mean") * 100
    top = g[g.clv > 0.8]
    out["clv_gt_0.8_by_window"] = top.groupby("w").apply(summ)
    out["clv_gt_0.8_by_r5_sign"] = top.groupby(top["r5"] > 0).apply(summ)
    return out
