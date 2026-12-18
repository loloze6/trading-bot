def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 10
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - H, H)
            allr += list(c[idx + H] / c[idx] - 1)
        drift[coin] = np.mean(allr)
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            r = pd.Series(c).pct_change()
            sig = r.rolling(20).std().values
            rv = r.values
            fc = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            f = b["forecast"].fillna(0).values
            for g in range(0, n - H, H):
                # first bar in cell meeting the price situation (sharp fall at t-2) in falling calm
                for t in range(g, min(g + H, n - H)):
                    e = t - 2
                    if e < 23 or not fc.iloc[t]:
                        continue
                    if not (rv[e] <= -2.0 * sig[e - 1]):
                        continue
                    slide = (c[t] / c[e] - 1) / sig[e]
                    prior = c[e - 1] / c[e - 22] - 1
                    raw = max(-slide, 0) / (1 + max(-prior, 0) * 100) if c[t] < c[e] else 0.0
                    ret = c[t + H] / c[t] - 1
                    rows.append(dict(coin=coin, w=w, dk=f"{w}_{pd.Timestamp(b['timestamp'].iloc[t]).dayofyear}_{pd.Timestamp(b['timestamp'].iloc[t]).year}",
                                     unrec=c[t] < c[e], slide=slide, prior=prior, raw=raw,
                                     un=-(ret - drift[coin]), fz=rv[e] / sig[e - 1], f=f[t]))
                    break
    df = pd.DataFrame(rows)
    def ct(s, keys):
        d = pd.DataFrame({"v": s - 0, "k": keys})
        m = d.v.mean()
        dev = (d.v - m).groupby(d.k).sum()
        D = len(dev)
        se = np.sqrt((dev ** 2).sum() * D / (D - 1)) / len(d)
        return pd.Series({"n": len(d), "days": D, "mean": m, "t": m / se})
    out = {}
    out["all sharp falls in falling calm"] = ct(df.un, df.dk)
    out["unrecovered"] = ct(df[df.unrec].un, df[df.unrec].dk)
    out["rebounded"] = ct(df[~df.unrec].un, df[~df.unrec].dk)
    u = df[df.unrec].copy()
    med = u.raw.median()
    out["unrec raw score half big"] = ct(u[u.raw > med].un, u[u.raw > med].dk)
    out["unrec raw score half small"] = ct(u[u.raw <= med].un, u[u.raw <= med].dk)
    ms = u.slide.median()
    out["unrec deeper slide half"] = ct(u[u.slide < ms].un, u[u.slide < ms].dk)
    out["unrec shallower slide half"] = ct(u[u.slide >= ms].un, u[u.slide >= ms].dk)
    mp = u.prior.median()
    out["unrec steeper prior half"] = ct(u[u.prior < mp].un, u[u.prior < mp].dk)
    out["unrec milder prior half"] = ct(u[u.prior >= mp].un, u[u.prior >= mp].dk)
    out["unrec by coin"] = u.groupby("coin").un.agg(["count", "mean"])
    out["unrec spearman"] = pd.Series({k: stats.spearmanr(u[k], u.un).correlation for k in ["raw", "slide", "prior", "fz"]})
    out["unrec forecast abs values"] = u.f.abs().round(2).value_counts().head(10)
    return out
