def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            o, hi, lo, c = b["open"], b["high"], b["low"], b["close"]
            ret = c.pct_change()
            swing = ret.rolling(20, min_periods=10).std() * c.shift(1)
            body_low = np.minimum(o, c)
            shadow = (body_low - lo) / swing
            rng = (hi - lo)
            cloc = (c - lo) / rng.replace(0, np.nan)
            drop = (o - lo) / swing
            inr = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            age = inr.groupby((~inr).cumsum()).cumsum()
            ret5 = c / c.shift(5) - 1
            for h in H:
                idx = np.arange(0, len(b) - h, h)
                for i in idx:
                    if not inr.iloc[i]:
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, ex=fr - drift[(coin, h)], tot=fr,
                                     shadow=shadow.iloc[i], cloc=cloc.iloc[i], drop=drop.iloc[i],
                                     age=age.iloc[i], fc=b["forecast"].iloc[i], r1=ret.iloc[i],
                                     ret5=ret5.iloc[i], year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    df = pd.DataFrame(rows)
    out = {}
    def slope(d, x):
        d = d[[x, "ex"]].dropna()
        if len(d) < 10: return (np.nan, np.nan, len(d))
        r = stats.linregress(d[x], d["ex"])
        return (r.slope, r.slope / r.stderr, len(d))
    s = []
    for h in H:
        d = df[df.h == h]
        for x in ["age", "shadow", "cloc", "drop", "r1", "ret5"]:
            sl, t, n = slope(d, x)
            s.append(dict(h=h, x=x, slope=sl, t=t, n=n))
    out["slopes"] = pd.DataFrame(s)
    g = []
    for h in H:
        d = df[df.h == h].dropna(subset=["shadow"]).copy()
        d["q"] = pd.qcut(d["shadow"], 3, labels=["low", "mid", "high"])
        for q, dd in d.groupby("q"):
            g.append(dict(h=h, q=q, n=len(dd), mean_ex=dd.ex.mean(), mean_tot=dd.tot.mean(),
                          t=dd.ex.mean() / (dd.ex.std() / np.sqrt(len(dd))), win=(dd.tot > 0).mean()))
    out["shadow_terciles"] = pd.DataFrame(g)
    a = []
    for h in [5, 10]:
        d = df[df.h == h].copy()
        d["ab"] = pd.cut(d["age"], [0, 20, 60, 120, 1000])
        for q, dd in d.groupby("ab"):
            a.append(dict(h=h, age=str(q), n=len(dd), mean_ex=dd.ex.mean(), mean_tot=dd.tot.mean(),
                          t=dd.ex.mean() / (dd.ex.std() / np.sqrt(max(len(dd), 2)))))
    out["age_buckets"] = pd.DataFrame(a)
    d = df[df.h == 5]
    out["by_coin_h5"] = d.groupby("coin").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_tot=("tot", "mean"),
                                             age_corr=("ex", lambda x: np.nan))
    out["by_year_h5"] = d.groupby("year").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_tot=("tot", "mean"))
    d3 = df[df.h == 3].dropna(subset=["shadow", "cloc"]).copy()
    d3["sq"] = pd.qcut(d3["shadow"], 2, labels=["short", "long"])
    d3["cq"] = pd.qcut(d3["cloc"], 2, labels=["nearlow", "nearhigh"])
    out["h3_shadow_x_closeloc"] = d3.groupby(["sq", "cq"]).agg(n=("ex", "size"), mean_ex=("ex", "mean"))
    return out
