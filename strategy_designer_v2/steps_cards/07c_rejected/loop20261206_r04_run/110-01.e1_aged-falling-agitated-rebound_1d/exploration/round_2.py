def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            o, hi, lo, c = b["open"], b["high"], b["low"], b["close"]
            ret = c.pct_change()
            swing = ret.rolling(20, min_periods=10).std() * c.shift(1)
            drop = (o - lo) / swing
            inr = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            grp = (~inr).cumsum()
            age = inr.groupby(grp).cumsum()
            starts_at_edge = inr.groupby(grp).transform(lambda s: bool(s.iloc[0]) if len(s) else False)
            first_in = inr.iloc[0]
            left_cut = (grp == grp.iloc[0]) & first_in
            for h in H:
                idx = np.arange(0, len(b) - h, h)
                for i in idx:
                    if not inr.iloc[i]:
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, ex=fr - drift[(coin, h)], tot=fr,
                                     age=age.iloc[i], fc=b["forecast"].iloc[i], drop=drop.iloc[i],
                                     cut=bool(left_cut.iloc[i]), r1=ret.iloc[i]))
    df = pd.DataFrame(rows)
    out = {}
    s = []
    for h in H:
        d = df[df.h == h]
        for x in ["fc", "age"]:
            for sub, dd in [("all", d), ("nocut", d[~d.cut]), ("cut", d[d.cut])]:
                dd = dd[[x, "ex"]].dropna()
                if len(dd) < 8:
                    continue
                r = stats.linregress(dd[x], dd["ex"])
                s.append(dict(h=h, x=x, sub=sub, n=len(dd), slope=r.slope, t=r.slope / r.stderr,
                              corr_fc_age=np.corrcoef(d["fc"], d["age"])[0, 1]))
    out["fc_vs_age_slopes"] = pd.DataFrame(s)
    d = df[df.h == 1].copy()
    d["ab"] = pd.cut(d["age"], [0, 10, 20, 30, 40, 60, 100, 400])
    out["h1_fine_age"] = d.groupby("ab").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_fc=("fc", "mean"),
                                           t=("ex", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))))
    d = df[df.h == 5].copy()
    d["ab"] = pd.cut(d["age"], [0, 10, 20, 30, 40, 60, 400])
    out["h5_fine_age"] = d.groupby("ab").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_tot=("tot", "mean"),
                                           mean_fc=("fc", "mean"))
    c = []
    for coin, dd in df[df.h == 1].groupby("coin"):
        dd = dd[["age", "ex"]].dropna()
        if len(dd) > 10:
            r = stats.linregress(dd["age"], dd["ex"])
            c.append(dict(coin=coin, n=len(dd), slope=r.slope, t=r.slope / r.stderr, maxage=dd.age.max()))
    out["h1_age_by_coin"] = pd.DataFrame(c)
    w = []
    for wn, dd in df[df.h == 1].groupby("w"):
        dd = dd[["age", "ex"]].dropna()
        if len(dd) > 10 and dd.age.std() > 0:
            r = stats.linregress(dd["age"], dd["ex"])
            w.append(dict(w=wn, n=len(dd), slope=r.slope, t=r.slope / r.stderr, mean_ex=dd.ex.mean()))
    out["h1_age_by_window"] = pd.DataFrame(w)
    d = df[df.h == 3].dropna(subset=["drop"]).copy()
    d["dq"] = pd.qcut(d["drop"], 3, labels=["small", "mid", "big"])
    out["h3_drop_terciles"] = d.groupby("dq").agg(n=("ex", "size"), mean_ex=("ex", "mean"), win=("tot", lambda x: (x > 0).mean()))
    out["n_inregime_bars_by_coin"] = df[df.h == 1].groupby("coin").size()
    return out
