def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    def tt(s):
        s = s.dropna()
        if len(s) < 3: return pd.Series({"mean%": np.nan, "t": np.nan, "n": len(s)})
        return pd.Series({"mean%": s.mean()*100, "t": s.mean()/(s.std()/np.sqrt(len(s))), "n": len(s)})
    # grid at h for each horizon separately, with signal features
    recs = {}
    for h in (5, 10, 20):
        rows = []
        for coin, ws in data["bars"].items():
            v = []
            sds = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c)-h, h)
                v += list(c[idx+h]/c[idx]-1)
            m = np.mean(v); sdh = np.std(v)
            for w, b in ws.items():
                c = b["close"].values
                r1 = pd.Series(c).pct_change()
                sd = r1.rolling(20).std()
                z = (r1/sd).values
                r20 = pd.Series(c).pct_change(20).values
                sd20 = (sd*np.sqrt(20)).values
                for i in range(0, len(c)-h, h):
                    rows.append({"coin": coin, "w": w, "year": pd.to_datetime(b["timestamp"].iloc[i]).year,
                                 "day": str(pd.to_datetime(b["timestamp"].iloc[i]).date()),
                                 "z": z[i], "r20": r20[i], "r20s": r20[i]/sd20[i] if sd20[i] > 0 else np.nan,
                                 "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                                 "x": c[i+h]/c[i]-1-m, "xs": (c[i+h]/c[i]-1-m)/sdh})
        recs[h] = pd.DataFrame(rows).dropna(subset=["r20", "z", "x"])
    for h in (5, 10, 20):
        D = recs[h].copy()
        D["q"] = pd.qcut(D["r20s"], 5, labels=False, duplicates="drop")
        out[f"h{h} by scaled r20 quintile"] = D.groupby("q")["x"].apply(tt).unstack()
        # day-clustered t for graded signal r20s*x
        D["p"] = D["r20s"]*D["xs"]
        g = D.groupby("day")["p"].sum()
        out[f"h{h} r20s*xs day-clustered"] = pd.Series({"mean": D.p.mean(), "t": g.mean()/(g.std()/np.sqrt(len(g)))*np.sqrt(len(g))/np.sqrt(len(g)) if False else g.sum()/np.sqrt((g**2).sum()), "days": len(g), "spearman": stats.spearmanr(D.r20s, D.x)[0]})
    D = recs[10].copy()
    D["reg"] = D.trend.astype(str)+" "+D.agit.astype(str)
    D["pos"] = D.r20 > 0
    out["h10 r20>0 minus r20<=0 by regime"] = D.groupby(["reg", "pos"])["x"].apply(lambda s: s.mean()*100).unstack()
    out["h10 r20s spearman by regime"] = D.groupby("reg").apply(lambda g: pd.Series({"rho": stats.spearmanr(g.r20s, g.x)[0], "n": len(g)}))
    out["h10 r20s spearman by year"] = D.groupby("year").apply(lambda g: pd.Series({"rho": stats.spearmanr(g.r20s, g.x)[0], "n": len(g)}))
    # outsized rise within r20>0: z graded? h5
    E = recs[5]; E = E[(E.r20 > 0) & (E.z > 0)].copy()
    out["h5 r20>0 & z>0 spearman z vs x"] = pd.Series({"rho": stats.spearmanr(E.z, E.x)[0], "n": len(E)})
    E2 = recs[5]; E2 = E2[E2.r20 > 0]
    out["h5 r20>0 z up vs down"] = E2.groupby(E2.z > 0)["x"].apply(tt).unstack()
    # concentration of book days
    bd = []
    for coin, ws in data["days"].items():
        for w, d in ws.items():
            bd.append(d[["book_return"]].assign(day=d["day"].astype(str)))
    B = pd.concat(bd).dropna()
    daily = B.groupby("day")["book_return"].mean().sort_values()
    n = len(daily)
    out["book daily concentration bps"] = pd.Series({"mean all": daily.mean()*1e4, "drop top 1%": daily.iloc[:int(n*0.99)].mean()*1e4,
        "drop top 5%": daily.iloc[:int(n*0.95)].mean()*1e4, "days": n})
    return out
