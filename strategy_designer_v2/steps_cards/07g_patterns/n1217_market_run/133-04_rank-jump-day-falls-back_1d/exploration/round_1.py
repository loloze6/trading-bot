def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(b)
            r1 = pd.Series(c).pct_change().values
            r5 = pd.Series(c).pct_change(5).values
            vol20 = pd.Series(r1).rolling(20).std().values
            rk = b["coin_rank"].values if "coin_rank" in b else np.full(n, np.nan)
            rkchg = pd.Series(rk).diff().values
            for h in (1, 3):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, day=str(b["timestamp"].iloc[i])[:10],
                                     fwd=c[i+h]/c[i]-1, r1=r1[i], r5=r5[i], vol=vol20[i], rk=rk[i], rkchg=rkchg[i],
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     wd=pd.Timestamp(b["timestamp"].iloc[i]).weekday(),
                                     pos=b["postRebalance_current_allocation"].iloc[i]))
    df = pd.DataFrame(rows)
    out = {}
    for h in (1, 3):
        d = df[df.h == h].copy()
        drift = d.groupby("coin")["fwd"].transform("mean")
        d["ex"] = d["fwd"] - drift
        d["z"] = d["ex"] / d.groupby("coin")["fwd"].transform("std")
        def grp(key):
            g = d.groupby(key)
            res = g["ex"].agg(["mean", "count"])
            res["t_day"] = g.apply(lambda x: (lambda s: s.mean()/s.std()*np.sqrt(len(s)))(x.groupby("day")["ex"].sum()))
            res["zmean"] = g["z"].mean()
            return res
        d["rkq"] = pd.qcut(d["rk"], 5, labels=False, duplicates="drop")
        out[f"h{h} by coin_rank quintile"] = grp("rkq")
        d["r1q"] = pd.qcut(d["r1"], 5, labels=False, duplicates="drop")
        out[f"h{h} by own 1d return quintile"] = grp("r1q")
        if h == 3:
            d["r5q"] = pd.qcut(d["r5"], 5, labels=False, duplicates="drop")
            out["h3 by 5d return quintile"] = grp("r5q")
            d["volq"] = pd.qcut(d["vol"], 5, labels=False, duplicates="drop")
            out["h3 by vol quintile"] = grp("volq")
            d["reg"] = d["tr"] + "_" + d["ag"]
            out["h3 by regime"] = grp("reg")
            d["reg_rk"] = d["reg"] + "_" + (d["rk"] > 0).map({True: "hi", False: "lo"})
            out["h3 by regime x rank side"] = grp("reg_rk")
            out["h3 by weekday"] = grp("wd")
            d["rkcq"] = pd.qcut(d["rkchg"], 5, labels=False, duplicates="drop")
            out["h3 by rank change quintile"] = grp("rkcq")
            out["h3 corr rk vs ex, spearman"] = str(stats.spearmanr(d["rk"], d["ex"], nan_policy="omit"))
    out["coin_rank describe"] = df[df.h == 1]["rk"].describe()
    return out
