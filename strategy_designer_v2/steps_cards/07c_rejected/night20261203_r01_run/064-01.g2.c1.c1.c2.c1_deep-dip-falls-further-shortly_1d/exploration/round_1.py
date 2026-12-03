def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (1, 3, 5, 10):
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
            r30 = c / c.shift(30) - 1
            vg20 = v.rolling(20).sum() / v.shift(20).rolling(20).sum() - 1
            vg30 = v.rolling(30).sum() / v.shift(30).rolling(30).sum() - 1
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            year = pd.to_datetime(b["timestamp"]).dt.year
            for h in (1, 3, 5, 10):
                for i in range(0, len(b) - h, h):
                    if not inreg.iloc[i]:
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, day=day.iloc[i], year=year.iloc[i],
                                     r10=r10.iloc[i], r30=r30.iloc[i], vg20=vg20.iloc[i], vg30=vg30.iloc[i],
                                     ex=fr - drift[(coin, h)], tot=fr))
    df = pd.DataFrame(rows)
    out = {}
    def summ(g):
        d = g.groupby("day")["ex"].sum()
        n = len(g)
        m = g["ex"].mean()
        se = g["ex"].std(ddof=1) / np.sqrt(n) if n > 1 else np.nan
        return pd.Series(dict(n=n, days=g["day"].nunique(), mean_ex=m, t=m / se if se else np.nan, mean_tot=g["tot"].mean()))
    # by horizon and r10 bucket
    df["r10b"] = pd.cut(df["r10"], [-9, -0.1, -0.03, 0, 0.05, 0.15, 9])
    out["by_h_r10bucket"] = df.dropna(subset=["r10"]).groupby(["h", "r10b"], observed=True).apply(summ)
    # vg30 tercile
    for vcol in ("vg20", "vg30"):
        sub = df.dropna(subset=[vcol]).copy()
        sub["vq"] = sub.groupby("h")[vcol].transform(lambda s: pd.qcut(s, 3, labels=["shrunk", "mid", "grown"]))
        out["by_h_" + vcol] = sub.groupby(["h", "vq"], observed=True).apply(summ)
    # correlations
    cor = []
    for h in (1, 3, 5, 10):
        s = df[df.h == h]
        for col in ("r10", "r30", "vg20", "vg30"):
            ss = s.dropna(subset=[col])
            if len(ss) > 10:
                rho, p = stats.spearmanr(ss[col], ss["ex"])
                cor.append(dict(h=h, var=col, n=len(ss), spearman=rho, p=p))
    out["spearman"] = pd.DataFrame(cor)
    s3 = df[df.h == 3]
    out["h3_by_coin"] = s3.groupby("coin").apply(summ)
    out["h3_by_year"] = s3.groupby("year").apply(summ)
    out["h3_r10neg_by_coin"] = s3[s3.r10 < 0].groupby("coin").apply(summ)
    return out
