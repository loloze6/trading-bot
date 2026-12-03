def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = (1, 3, 5, 7)
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            r10 = c / c.shift(10) - 1
            r5 = c / c.shift(5) - 1
            z10 = (r10 - r10.rolling(60, min_periods=20).mean()) / r10.rolling(60, min_periods=20).std()
            vg30 = v.rolling(30).sum() / v.shift(30).rolling(30).sum() - 1
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            ts = pd.to_datetime(b["timestamp"])
            day = ts.dt.floor("D"); year = ts.dt.year
            for h in H:
                for i in range(0, len(b) - h, h):
                    if not inreg.iloc[i]:
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, day=day.iloc[i], year=year.iloc[i],
                                     r10=r10.iloc[i], r5=r5.iloc[i], z10=z10.iloc[i], vg30=vg30.iloc[i],
                                     ex=fr - drift[(coin, h)], tot=fr))
    df = pd.DataFrame(rows)
    def summ(g):
        G = g["day"].nunique(); n = len(g); m = g["ex"].mean()
        dev = (g["ex"] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev ** 2).sum() * G / max(G - 1, 1)) / n if G > 1 else np.nan
        return pd.Series(dict(n=n, days=G, mean_ex=m, t_cl=m / se if se else np.nan, mean_tot=g["tot"].mean()))
    out = {}
    neg = df[df.r10 < 0].copy()
    out["r10neg_by_h"] = neg.groupby("h").apply(summ)
    out["r10neg_by_h_year"] = neg[neg.h.isin([5, 7])].groupby(["h", "year"]).apply(summ)
    out["r10neg_by_h_coin"] = neg[neg.h.isin([5, 7])].groupby(["h", "coin"]).apply(summ)
    neg2 = neg.dropna(subset=["z10"]).copy()
    neg2["zb"] = pd.cut(neg2["z10"], [-99, -1.5, -0.75, 0, 99])
    out["r10neg_by_z10"] = neg2.groupby(["h", "zb"], observed=True).apply(summ)
    n5 = df[df.r5 < 0].copy()
    out["r5neg_by_h"] = n5.groupby("h").apply(summ)
    sub = neg.dropna(subset=["vg30"]).copy()
    sub["vq"] = pd.cut(sub["vg30"], [-9, -0.15, 0.1, 99], labels=["shrunk", "flat", "grown"])
    out["r10neg_vg30"] = sub.groupby(["h", "vq"], observed=True).apply(summ)
    cor = []
    for h in H:
        s = df[(df.h == h)].dropna(subset=["vg30"])
        rho, p = stats.spearmanr(s["vg30"], s["ex"])
        cor.append(dict(h=h, set="all", n=len(s), rho_vg30=rho, p=p))
        s = sub[sub.h == h]
        if len(s) > 10:
            rho, p = stats.spearmanr(s["vg30"], s["ex"])
            cor.append(dict(h=h, set="r10<0", n=len(s), rho_vg30=rho, p=p))
    out["spearman_vg30"] = pd.DataFrame(cor)
    return out
