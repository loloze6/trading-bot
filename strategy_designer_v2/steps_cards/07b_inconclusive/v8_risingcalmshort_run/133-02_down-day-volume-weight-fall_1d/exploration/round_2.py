def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            allr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(allr) if allr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            dn = c.diff() < 0; up = c.diff() > 0
            vd = (v.where(dn)).rolling(10, min_periods=1).mean()
            vu = (v.where(up)).rolling(10, min_periods=1).mean()
            nd = dn.rolling(10).sum(); nu = up.rolling(10).sum()
            sk = np.log(vd / vu)
            sk[(nd < 1) | (nu < 1)] = np.nan
            ret10 = c / c.shift(10) - 1
            for h in H:
                idx = np.arange(0, len(b) - h, h)
                for i in idx:
                    rows.append(dict(coin=coin, w=w, h=h, i=i,
                        day=str(b["timestamp"].iloc[i])[:10],
                        year=str(b["timestamp"].iloc[i])[:4],
                        rc=(b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "calm"),
                        sk=sk.iloc[i], fc=b["forecast"].iloc[i], ret10=ret10.iloc[i],
                        ex=-(c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]),
                        tot=-(c.iloc[i + h] / c.iloc[i] - 1)))
    df = pd.DataFrame(rows).dropna(subset=["sk"])
    rc = df[df["rc"]]
    out = {}
    def summ(g):
        n = len(g)
        if n < 2:
            return pd.Series(dict(n=n, ex_short=np.nan, tot_short=np.nan, t=np.nan, days=np.nan))
        d = g.groupby("day")["ex"].apply(lambda x: (x - g["ex"].mean()).sum())
        D = len(d)
        se = np.sqrt(D / max(D - 1, 1) * (d ** 2).sum()) / n
        return pd.Series(dict(n=n, ex_short=g["ex"].mean(), tot_short=g["tot"].mean(), t=g["ex"].mean() / se, days=D))
    r = []
    for h in H:
        for name, g in [("sk>0", rc[(rc["h"] == h) & (rc["sk"] > 0)]), ("sk<=0", rc[(rc["h"] == h) & (rc["sk"] <= 0)]), ("all_rc", rc[rc["h"] == h])]:
            s = summ(g); s["h"] = h; s["grp"] = name; r.append(s)
    out["rc_by_h"] = pd.DataFrame(r)
    for h in [1, 3, 5, 10]:
        g = rc[rc["h"] == h].copy()
        g["q"] = pd.qcut(g["sk"], 5, labels=False)
        out[f"rc_sk_quint_h{h}"] = g.groupby("q").apply(summ)
        out[f"spearman_h{h}"] = str(stats.spearmanr(g["sk"], g["ex"]))
    g = rc[(rc["h"] == 3) & (rc["sk"] > 0)].copy()
    out["h3_pos_by_coin"] = g.groupby("coin").apply(summ)
    out["h3_pos_by_year"] = g.groupby("year").apply(summ)
    o = df[(~df["rc"]) & (df["h"] == 3)].copy()
    o["q"] = pd.qcut(o["sk"], 5, labels=False)
    out["notrc_h3_quint"] = o.groupby("q").apply(summ)
    g["r10q"] = pd.qcut(g["ret10"], 3, labels=False)
    out["h3_pos_by_ret10_tercile"] = g.groupby("r10q").apply(summ)
    g5 = rc[(rc["h"] == 5) & (rc["sk"] > 0)].copy()
    out["h5_pos_by_coin"] = g5.groupby("coin").apply(summ)
    return out
