def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float).values
            n = len(b)
            reg = (b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)).values
            for h in (5, 10, 20):
                for start in range(0, n - h, h):
                    seen = set()
                    for i in range(max(start, 3), min(start + h, n - h)):
                        own = c[i] / c[i-3] - 1
                        r = O[i] / O[i-3] - 1
                        r = r[~np.isnan(r)]
                        if len(r) < 3 or np.isnan(own):
                            continue
                        sd = np.mean(r < 0); su = np.mean(r > 0)
                        if own < 0:
                            cat = "broad fall" if sd > 0.5 else "lone fall"
                        else:
                            cat = "broad rise" if su > 0.5 else "lone rise"
                        key = (cat, reg[i])
                        if key in seen:
                            continue
                        seen.add(key)
                        rows.append(dict(coin=coin, win=w, h=h, ts=b["timestamp"].iloc[i],
                                         year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                         own=own, sd=sd, su=su, cat=cat, reg=reg[i],
                                         med_other=np.median(r),
                                         fwd=c[i+h] / c[i] - 1))
    d = pd.DataFrame(rows)
    # drift: coin mean non-overlapping h return over all windows
    dr = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"].values.astype(float)
            for h in (5, 10, 20):
                for i in range(0, len(c) - h, h):
                    dr.append(dict(coin=coin, h=h, r=c[i+h]/c[i]-1))
    dr = pd.DataFrame(dr).groupby(["coin", "h"])["r"].agg(["mean", "std"]).reset_index()
    d = d.merge(dr, on=["coin", "h"])
    d["unus"] = d["fwd"] - d["mean"]
    d["fc"] = d["reg"] == "falling calm"

    def summ(g):
        n = len(g); m = g["unus"].mean()
        dev = g.groupby("ts")["unus"].apply(lambda v: (v - m).sum())
        J = len(dev)
        se = np.sqrt(J / max(J - 1, 1) * (dev ** 2).sum()) / n if J > 1 else np.nan
        return pd.Series(dict(n=n, days=J, mean_unus=m, t=m / se if se and se > 0 else np.nan,
                              mean_total=g["fwd"].mean(), strength=(g["unus"]/g["std"]).mean()))

    out = {}
    out["fc first-per-cell by cat x h"] = d[d.fc].groupby(["cat", "h"]).apply(summ)
    out["all by cat x h"] = d.groupby(["cat", "h"]).apply(summ)
    f = d[d.fc & (d.own < 0)].copy()
    f["sd_bin"] = pd.cut(f["sd"], [-0.01, 0.34, 0.67, 0.9, 1.0])
    out["fc own fall by share-down bin x h"] = f.groupby(["h", "sd_bin"]).apply(summ)
    # graded: slope of unus on sd among own falls in fc, and own fall size
    res = {}
    for h in (5, 10, 20):
        g = f[f.h == h]
        if len(g) > 5:
            x = g["sd"].values; y = g["unus"].values
            res[f"h{h} corr(sd,unus)"] = np.corrcoef(x, y)[0, 1]
            res[f"h{h} corr(own,unus)"] = np.corrcoef(g["own"].values, y)[0, 1]
            res[f"h{h} n"] = len(g)
    out["fc own fall graded"] = pd.Series(res)
    a = d[(d.own < 0)].copy()
    a["sd_bin"] = pd.cut(a["sd"], [-0.01, 0.34, 0.67, 0.9, 1.0])
    out["all regimes own fall by sd bin, h10"] = a[a.h == 10].groupby("sd_bin").apply(summ)
    bf = d[d.fc & (d.cat == "broad fall") & (d.h == 10)]
    out["fc broad fall h10 by coin"] = bf.groupby("coin").apply(summ)
    out["fc broad fall h10 by year"] = bf.groupby("year").apply(summ)
    bfa = d[(d.cat == "broad fall") & (d.h == 10)]
    out["broad fall h10 by regime"] = bfa.groupby("reg").apply(summ)
    return out
