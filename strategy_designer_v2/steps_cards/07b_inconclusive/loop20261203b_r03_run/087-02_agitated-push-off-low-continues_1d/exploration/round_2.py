def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []; cases = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol = r.rolling(30, min_periods=20).std()
            low3 = c.rolling(3, min_periods=3).min()
            push = (c - low3) / low3 / vol
            r3s = (c / c.shift(3) - 1) / (vol * np.sqrt(3))
            ts = pd.to_datetime(b["timestamp"])
            f = b["forecast"].astype(float).fillna(0)
            n = len(b)
            for h in (3, 5):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    rows.append(dict(coin=coin, win=w, h=h, year=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                        ra=(b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "agitated"),
                        push=push.iloc[i], r3s=r3s.iloc[i], fwd=fwd.iloc[i], vol=vol.iloc[i]))
            # step-5-like cases: forecast rises >= 2 from its low since last bet, first per 3-bar cell
            fwd3 = c.shift(-3) / c - 1
            lowf = 0.0; lastcell = -1
            for i in range(n):
                if f.iloc[i] <= 0:
                    lowf = 0.0; continue
                lowf = min(lowf, f.iloc[i])
                if f.iloc[i] - lowf >= 2 and i // 3 != lastcell:
                    cases.append(dict(coin=coin, win=w, year=ts.iloc[i].year, day=ts.iloc[i].normalize(),
                                      f=f.iloc[i], push=push.iloc[i], fwd=fwd3.iloc[i]))
                    lastcell = i // 3; lowf = f.iloc[i]
    d = pd.DataFrame(rows).dropna(subset=["fwd", "push"])
    drift = d.groupby(["coin", "h"])["fwd"].mean().rename("drift")
    d = d.join(drift, on=["coin", "h"]); d["ex"] = d["fwd"] - d["drift"]

    def tday(x):
        n = len(x); m = x["ex"].mean()
        if n < 3: return pd.Series(dict(n=n, days=x["day"].nunique(), mean=m, t=np.nan))
        g = x.groupby("day")["ex"].sum(); k = x.groupby("day").size()
        se = np.sqrt(((g - m * k) ** 2).sum()) / n
        return pd.Series(dict(n=n, days=len(g), mean=m, t=m / se if se > 0 else np.nan))
    out = {}
    ra = d[d.ra]
    for h in (3, 5):
        x = ra[ra.h == h]
        out[f"RA h{h} push>=1"] = tday(x[x.push >= 1])
        out[f"RA h{h} push in (1,2.5]"] = tday(x[(x.push > 1) & (x.push <= 2.5)])
        out[f"RA h{h} push<=1"] = tday(x[x.push <= 1])
        xx = x.dropna(subset=["r3s"]).copy()
        xx["rbin"] = pd.cut(xx["r3s"], [-100, -1, 0, 0.5, 1, 1.5, 100])
        out[f"RA h{h} by scaled 3d return"] = xx.groupby("rbin").apply(tday)
        out[f"RA h{h} spearman r3s vs ex"] = str(stats.spearmanr(xx.r3s, xx.ex))
        y = xx[xx.r3s > 0]
        out[f"RA h{h} spearman r3s vs ex (r3s>0)"] = str(stats.spearmanr(y.r3s, y.ex))
    cs = pd.DataFrame(cases).dropna(subset=["fwd"])
    cs = cs.join(drift.xs(3, level="h"), on="coin"); cs["ex"] = cs["fwd"] - cs["drift"]
    out["forecast cases all"] = tday(cs)
    med = cs["f"].median()
    out["forecast cases by half"] = cs.groupby(cs["f"] > med).apply(tday)
    cs["pb"] = pd.cut(cs["push"], [-0.01, 2, 2.5, 3, 100])
    out["forecast cases by push"] = cs.groupby("pb").apply(tday)
    out["forecast cases by coin"] = cs.groupby("coin").apply(tday)
    out["forecast cases by year"] = cs.groupby("year").apply(tday)
    return out
