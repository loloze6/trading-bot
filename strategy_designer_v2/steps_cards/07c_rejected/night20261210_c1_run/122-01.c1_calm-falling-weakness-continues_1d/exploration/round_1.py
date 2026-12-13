def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            for h in (5, 10, 20, 40):
                for i in range(0, n - h, h):
                    if i < 20:
                        continue
                    rows.append(dict(coin=coin, win=w, h=h, i=i,
                                     past=c[i]/c[i-20]-1, fwd=c[i+h]/c[i]-1,
                                     trend=b["regime_trend"].iat[i], agit=b["regime_agitation"].iat[i],
                                     year=pd.Timestamp(b["timestamp"].iat[i]).year,
                                     day=pd.Timestamp(b["timestamp"].iat[i]).normalize()))
    df = pd.DataFrame(rows)
    drift = df.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["fwd"] - df["drift"]
    df["reg"] = df["trend"] + " " + df["agit"]
    # correlation past vs excess fwd by regime and horizon
    res = []
    for (reg, h), g in df.groupby(["reg", "h"]):
        if len(g) < 15:
            continue
        r, p = stats.pearsonr(g["past"], g["ex"])
        neg = g[g["past"] < 0]
        # short gain on falling past, size-weighted
        sg = -neg["ex"]
        res.append(dict(reg=reg, h=h, n=len(g), corr=round(r, 3),
                        n_neg=len(neg), short_ex_mean=round(sg.mean(), 4),
                        t_short=round(sg.mean()/(sg.std()/np.sqrt(len(sg))), 2) if len(sg) > 2 else np.nan))
    out["by_regime_h"] = pd.DataFrame(res)
    # falling calm, 20d: quartiles of past
    fc = df[(df.reg == "falling calm")]
    q = []
    for h in (5, 10, 20, 40):
        g = fc[fc.h == h].copy()
        g["qq"] = pd.qcut(g["past"], 4, labels=False, duplicates="drop")
        a = g.groupby("qq").agg(past=("past", "mean"), ex=("ex", "mean"), n=("ex", "size"),
                                sd=("ex", "std"))
        a["t"] = a["ex"]/(a["sd"]/np.sqrt(a["n"]))
        a["h"] = h
        q.append(a.reset_index())
    out["falling_calm_quartiles"] = pd.concat(q).round(4)
    # falling calm, 20d: by year and coin, short gain on past<0
    g = fc[(fc.h == 20) & (fc.past < 0)]
    out["fc20_by_year"] = g.groupby("year")["ex"].agg(["mean", "count"]).round(4)
    out["fc20_by_coin"] = g.groupby("coin")["ex"].agg(["mean", "count"]).round(4)
    # falling agitated similar
    fa = df[(df.reg == "falling agitated")]
    q = []
    for h in (5, 10, 20):
        gg = fa[fa.h == h].copy()
        gg["qq"] = pd.qcut(gg["past"], 4, labels=False, duplicates="drop")
        a = gg.groupby("qq").agg(past=("past", "mean"), ex=("ex", "mean"), n=("ex", "size"), sd=("ex", "std"))
        a["t"] = a["ex"]/(a["sd"]/np.sqrt(a["n"]))
        a["h"] = h
        q.append(a.reset_index())
    out["falling_agit_quartiles"] = pd.concat(q).round(4)
    out["drift20_mean"] = float(df[df.h == 20]["drift"].mean())
    return out
