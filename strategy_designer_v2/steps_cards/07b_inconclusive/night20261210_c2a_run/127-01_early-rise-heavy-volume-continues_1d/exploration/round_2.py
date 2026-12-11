def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for H in (3, 5, 10):
            allr = []; recs = []
            for w, b in wins.items():
                b = b.reset_index(drop=True)
                c = b["close"].astype(float); v = b["volume"].astype(float)
                vr = v / v.shift(1).rolling(30, min_periods=20).mean()
                sma = c.rolling(20, min_periods=20).mean()
                sd = c.pct_change().rolling(20, min_periods=20).std()
                st = (c / sma - 1) / sd
                fwd = c.shift(-H) / c - 1
                ts = pd.to_datetime(b["timestamp"])
                for i in range(0, len(b), H):
                    if i + H < len(b):
                        allr.append(fwd.iloc[i])
                        recs.append(dict(coin=coin, H=H, day=ts.iloc[i].normalize(), year=ts.iloc[i].year,
                                         fwd=fwd.iloc[i], vr=vr.iloc[i], st=st.iloc[i],
                                         tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i]))
            m = np.nanmean(allr)
            for r in recs:
                r["ex"] = r["fwd"] - m
            rows += recs
    df = pd.DataFrame(rows).dropna(subset=["ex", "vr", "st"])
    ris = df[(df.tr == "rising")].copy()

    def summ(g):
        d = g.groupby("day")["ex"].sum(); n = len(g); mu = g["ex"].mean()
        if len(d) < 2: return pd.Series(dict(n=n, days=len(d), mean=mu, median=g["ex"].median(), t=np.nan))
        se = np.sqrt(len(d) / (len(d) - 1) * ((d - mu * g.groupby("day").size()) ** 2).sum()) / n
        return pd.Series(dict(n=n, days=len(d), mean=mu, median=g["ex"].median(), t=mu / se))

    out = {}
    hv = ris[ris.vr > 1].copy()
    hv["stq"] = hv.groupby("H")["st"].transform(lambda s: pd.qcut(s, 3, labels=False))
    out["heavy: horizon x stretch tercile"] = hv.groupby(["H", "stq"]).apply(summ)
    h5 = hv[hv.H == 5]
    out["heavy H5 stretch tercile, no DOGE"] = h5[h5.coin != "DOGEUSD"].groupby("stq").apply(summ)
    out["heavy H5 top stretch tercile by year"] = h5[h5.stq == 2].groupby("year").apply(summ)
    out["heavy H5 top stretch tercile by coin"] = h5[h5.stq == 2].groupby("coin").apply(summ)
    out["heavy H5 top stretch tercile by agitation"] = h5[h5.stq == 2].groupby("ag").apply(summ)
    from scipy.stats import spearmanr
    cr = {}
    for H in (3, 5, 10):
        g = hv[hv.H == H]
        cr[H] = dict(rho_st=spearmanr(g.st, g.ex)[0], rho_vr=spearmanr(g.vr, g.ex)[0],
                     rho_st_noDOGE=spearmanr(g[g.coin != "DOGEUSD"].st, g[g.coin != "DOGEUSD"].ex)[0])
    out["heavy: rank corr of excess"] = pd.DataFrame(cr)
    r5 = ris[ris.H == 5].copy()
    r5["stq"] = pd.qcut(r5.st, 3, labels=False)
    r5["heavy"] = r5.vr > 1
    out["H5 top stretch: heavy minus light"] = r5[r5.stq == 2].groupby("heavy").apply(summ)
    return out
