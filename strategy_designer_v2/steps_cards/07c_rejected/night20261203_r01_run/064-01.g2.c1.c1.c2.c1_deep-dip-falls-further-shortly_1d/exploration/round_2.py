def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (1, 3, 5):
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
            r3 = c / c.shift(3) - 1
            dd20 = c / c.rolling(20).max() - 1
            vg30 = v.rolling(30).sum() / v.shift(30).rolling(30).sum() - 1
            v5 = v.rolling(5).sum() / v.shift(5).rolling(25).sum() * 5 - 1
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            for h in (1, 3, 5):
                for i in range(0, len(b) - h, h):
                    if not inreg.iloc[i]:
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, day=day.iloc[i], r10=r10.iloc[i], r3=r3.iloc[i],
                                     dd20=dd20.iloc[i], vg30=vg30.iloc[i], v5=v5.iloc[i],
                                     ex=fr - drift[(coin, h)], tot=fr))
    df = pd.DataFrame(rows)
    def summ(g):
        d = g.groupby("day")["ex"].sum()
        G = len(d); n = len(g); m = g["ex"].mean()
        dev = (g["ex"] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev ** 2).sum() * G / max(G - 1, 1)) / n if G > 1 else np.nan
        return pd.Series(dict(n=n, days=G, mean_ex=m, t_cl=m / se if se else np.nan, mean_tot=g["tot"].mean()))
    out = {}
    df["r10b"] = pd.cut(df["r10"], [-9, -0.1, -0.03, 0, 0.15, 9])
    out["r10b_clustered"] = df.dropna(subset=["r10"]).groupby(["h", "r10b"], observed=True).apply(summ)
    df["r3b"] = pd.cut(df["r3"], [-9, -0.08, -0.03, 0, 0.05, 9])
    out["r3b"] = df.dropna(subset=["r3"]).groupby(["h", "r3b"], observed=True).apply(summ)
    df["ddb"] = pd.cut(df["dd20"], [-9, -0.25, -0.15, -0.07, -0.02, 0.001])
    out["dd20b"] = df.dropna(subset=["dd20"]).groupby(["h", "ddb"], observed=True).apply(summ)
    sub = df.dropna(subset=["vg30", "r10"]).copy()
    sub["vq"] = sub.groupby("h")["vg30"].transform(lambda s: pd.qcut(s, 3, labels=["shrunk", "mid", "grown"]))
    sub["dn"] = np.where(sub["r10"] < 0, "r10<0", "r10>=0")
    out["vg30_x_r10sign"] = sub.groupby(["h", "dn", "vq"], observed=True).apply(summ)
    sub2 = df.dropna(subset=["v5"]).copy()
    sub2["vq"] = sub2.groupby("h")["v5"].transform(lambda s: pd.qcut(s, 3, labels=["low", "mid", "high"]))
    out["v5_week_vol"] = sub2.groupby(["h", "vq"], observed=True).apply(summ)
    cor = []
    for h in (1, 3, 5):
        s = df[(df.h == h)]
        for col in ("r3", "dd20", "v5"):
            ss = s.dropna(subset=[col])
            rho, p = stats.spearmanr(ss[col], ss["ex"])
            cor.append(dict(h=h, var=col, n=len(ss), spearman=rho, p=p))
    out["spearman"] = pd.DataFrame(cor)
    return out
