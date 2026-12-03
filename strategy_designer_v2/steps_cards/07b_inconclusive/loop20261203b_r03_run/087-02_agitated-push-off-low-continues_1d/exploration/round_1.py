def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol = r.rolling(30, min_periods=20).std()
            low3 = c.rolling(3, min_periods=3).min()
            push = (c - low3) / low3 / vol
            ret5 = c / c.shift(5) - 1
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            for h in (1, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    rows.append(dict(coin=coin, win=w, h=h, i=i, year=ts.iloc[i].year,
                                     day=ts.iloc[i].normalize(),
                                     ra=(b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "agitated"),
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                     push=push.iloc[i], fwd=fwd.iloc[i], vol=vol.iloc[i], r1=r.iloc[i], ret5=ret5.iloc[i]))
    d = pd.DataFrame(rows).dropna(subset=["fwd", "push"])
    drift = d.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    d = d.join(drift, on=["coin", "h"])
    d["ex"] = d["fwd"] - d["drift"]
    d["str"] = d["ex"] / (d["vol"] * np.sqrt(d["h"]))

    def tday(x):
        g = x.groupby("day")["ex"].sum()
        n = len(x); m = x["ex"].mean()
        if n < 3: return pd.Series(dict(n=n, days=len(g), mean=m, t=np.nan))
        se = np.sqrt(((g - m * x.groupby("day").size()) ** 2).sum()) / n
        return pd.Series(dict(n=n, days=len(g), mean=m, t=m / se if se > 0 else np.nan))

    out = {}
    ra = d[d.ra]
    out["RA by horizon, push>=2"] = ra[ra.push >= 2].groupby("h").apply(tday)
    out["RA by horizon, all bars"] = ra.groupby("h").apply(tday)
    ra3 = ra[ra.h == 3].copy()
    ra3["pbin"] = pd.cut(ra3["push"], [-0.01, 0.5, 1, 2, 3, 4, 100])
    out["RA h3 by push bin"] = ra3.groupby("pbin").apply(tday)
    ra5 = ra[ra.h == 5].copy()
    ra5["pbin"] = pd.cut(ra5["push"], [-0.01, 0.5, 1, 2, 3, 4, 100])
    out["RA h5 by push bin"] = ra5.groupby("pbin").apply(tday)
    s = ra3[ra3.push >= 2]
    out["RA h3 push>=2 by coin"] = s.groupby("coin").apply(tday)
    out["RA h3 push>=2 by year"] = s.groupby("year").apply(tday)
    out["RA h3 push>=2 by window"] = s.groupby("win").apply(tday)
    out["RA h3 spearman push vs ex (all RA)"] = str(stats.spearmanr(ra3.push, ra3.ex))
    out["RA h3 spearman push vs ex (push>=2)"] = str(stats.spearmanr(s.push, s.ex))
    # other regimes for contrast, h3, push>=2
    a3 = d[(d.h == 3) & (d.push >= 2)]
    out["h3 push>=2 by trend/agit"] = a3.groupby(["trend", "agit"]).apply(tday)
    out["RA share of grid bars h3"] = float(d[d.h == 3].ra.mean())
    return out
