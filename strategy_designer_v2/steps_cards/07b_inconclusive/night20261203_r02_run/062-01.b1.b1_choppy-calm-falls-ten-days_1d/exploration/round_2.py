def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    out = {}
    H = [10, 20]
    drift = {}
    for c in bars:
        for h in H:
            rs = []
            for w, df in bars[c].items():
                cl = df["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for c in bars:
        for w, df in bars[c].items():
            df = df.reset_index(drop=True)
            cl = pd.Series(df["close"].values)
            inreg = ((df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")).values
            r = cl.pct_change()
            sd30 = r.rolling(30).std().values
            r5 = cl.pct_change(5).values
            r10 = cl.pct_change(10).values
            r20 = cl.pct_change(20).values
            fc = df["forecast"].values
            ts = pd.to_datetime(df["timestamp"])
            clv = cl.values
            for h in H:
                for i in range(0, len(clv) - h, h):
                    if not inreg[i] or not (sd30[i] > 0):
                        continue
                    ret = clv[i + h] / clv[i] - 1
                    rows.append(dict(coin=c, h=h, f=fc[i], tot=-ret, exc=-(ret - drift[(c, h)]),
                                     z5=r5[i] / (sd30[i] * np.sqrt(5)),
                                     z10=r10[i] / (sd30[i] * np.sqrt(10)),
                                     z20=r20[i] / (sd30[i] * np.sqrt(20)),
                                     day=ts.iloc[i].normalize(), year=ts.iloc[i].year))
    d = pd.DataFrame(rows)

    def tc(g):
        dev = g["exc"] - g["exc"].mean()
        s = dev.groupby(g["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / len(g)
        return pd.Series(dict(n=len(g), days=g["day"].nunique(), mean=g["exc"].mean(),
                              tot=g["tot"].mean(), t=g["exc"].mean() / se if se > 0 else np.nan))
    for h in H:
        dh = d[d.h == h].copy()
        out[f"h{h}_all_inregime"] = tc(dh)
        for z in ["z5", "z10", "z20"]:
            dz = dh.dropna(subset=[z]).copy()
            dz["q"] = pd.qcut(dz[z].rank(method="first"), 4, labels=["most_fallen", "q2", "q3", "most_risen"])
            out[f"h{h}_by_{z}_quartile"] = dz.groupby("q").apply(tc)
            out[f"h{h}_corr_{z}_vs_exc"] = float(dz[[z, "exc"]].corr(method="spearman").iloc[0, 1])
        dn = dh[dh["z5"] < 0]
        out[f"h{h}_z5neg"] = tc(dn)
        dn20 = dh[dh["z20"] < 0]
        out[f"h{h}_z20neg"] = tc(dn20)
        out[f"h{h}_z20neg_by_coin"] = dn20.groupby("coin").apply(tc)
    return out
