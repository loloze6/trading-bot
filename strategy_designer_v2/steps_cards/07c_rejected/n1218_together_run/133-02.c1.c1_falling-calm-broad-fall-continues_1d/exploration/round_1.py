def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float).values
            n = len(b)
            for h in (3, 5, 10, 20):
                for i in range(0, n - h, h):
                    if i < 3:
                        continue
                    own = c[i] / c[i-3] - 1
                    r = O[i] / O[i-3] - 1
                    r = r[~np.isnan(r)]
                    if len(r) < 3:
                        continue
                    rows.append(dict(coin=coin, win=w, h=h, ts=b["timestamp"].iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     own=own, sd=np.mean(r < 0), su=np.mean(r > 0),
                                     med_other=np.median(r),
                                     fwd=c[i+h] / c[i] - 1,
                                     reg=f"{b['regime_trend'].iloc[i]} {b['regime_agitation'].iloc[i]}"))
    d = pd.DataFrame(rows)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["unus"] = d["fwd"] - d["drift"]
    def cat(x):
        if x.own < 0:
            return "broad fall" if x.sd > 0.5 else "lone fall"
        return "broad rise" if x.su > 0.5 else "lone rise"
    d["cat"] = d.apply(cat, axis=1)
    d["fc"] = d["reg"] == "falling calm"

    def summ(g):
        s = g.groupby("ts")["unus"].sum() - 0  # cluster
        n = len(g); m = g["unus"].mean()
        dev = g.groupby("ts")["unus"].apply(lambda v: (v - m).sum())
        J = len(dev)
        se = np.sqrt(J / max(J - 1, 1) * (dev ** 2).sum()) / n if J > 1 else np.nan
        return pd.Series(dict(n=n, days=J, mean_unus=m, t=m / se if se else np.nan,
                              mean_total=g["fwd"].mean()))

    out = {}
    out["fc by cat x h"] = d[d.fc].groupby(["cat", "h"]).apply(summ)
    out["all regimes by cat x h"] = d.groupby(["cat", "h"]).apply(summ)
    out["by regime, cat, h10"] = d[d.h == 10].groupby(["reg", "cat"]).apply(summ)
    fcf = d[d.fc & (d.own < 0)].copy()
    fcf["sd_bin"] = pd.cut(fcf["sd"], [-0.01, 0.25, 0.5, 0.75, 0.95, 1.0])
    out["fc own fall by share-down bin x h"] = fcf.groupby(["h", "sd_bin"]).apply(summ)
    bf = d[d.fc & (d.cat == "broad fall") & (d.h == 10)]
    out["fc broad fall h10 by coin"] = bf.groupby("coin").apply(summ)
    out["fc broad fall h10 by year"] = bf.groupby("year").apply(summ)
    return out
