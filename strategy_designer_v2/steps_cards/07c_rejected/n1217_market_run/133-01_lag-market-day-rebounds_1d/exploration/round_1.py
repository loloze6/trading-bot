def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float).values
            m = b["market_return"].astype(float).values
            n = len(b)
            lr = np.full(n, np.nan); lr[1:] = np.log(c[1:]/c[:-1])
            mlog = np.log1p(m)
            gap = lr - mlog
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    fwd = c[i+h]/c[i]-1
                    fm = np.expm1(np.nansum(mlog[i+1:i+h+1]))
                    rows.append(dict(coin=coin, w=w, h=h, gap=gap[i], mkt=mlog[i], fwd=fwd,
                                     fex=fwd-fm, fc=b["forecast"].iloc[i],
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     yr=pd.Timestamp(day[i]).year, day=day[i]))
    df = pd.DataFrame(rows).dropna(subset=["gap", "fwd"])
    out = {}
    out["market_return scale"] = pd.Series({"mean": df["mkt"].mean(), "sd": df["mkt"].std(), "gap sd": df["gap"].std()})
    for h in (1, 3, 5, 10):
        d = df[df.h == h].copy()
        d["ex"] = d["fwd"] - d.groupby("coin")["fwd"].transform("mean")
        res = {}
        def tday(s, dd):
            g = (s).groupby(dd["day"]).sum()
            return g.sum()/ (np.sqrt((g**2).sum())) if len(g) > 1 else np.nan
        for nm, sub in [("lag", d[d.gap < 0]), ("lead", d[d.gap > 0])]:
            res[nm + " n"] = len(sub)
            res[nm + " mean ex %"] = 100*sub["ex"].mean()
            res[nm + " t(day)"] = tday(sub["ex"] - 0, sub)
            res[nm + " mean coin-minus-mkt fwd %"] = 100*sub["fex"].mean()
        # slope of ex on gap, all
        sl = stats.linregress(d["gap"], d["ex"])
        res["slope ex~gap"] = sl.slope; res["t ex~gap"] = sl.slope/sl.stderr
        sl2 = stats.linregress(d["gap"], d["fex"])
        res["slope rel~gap"] = sl2.slope; res["t rel~gap"] = sl2.slope/sl2.stderr
        sl3 = stats.linregress(d["mkt"], d["ex"])
        res["slope ex~mkt"] = sl3.slope; res["t ex~mkt"] = sl3.slope/sl3.stderr
        out[f"h{h}"] = pd.Series(res)
    d = df[df.h == 3].copy()
    d["ex"] = d["fwd"] - d.groupby("coin")["fwd"].transform("mean")
    d["q"] = pd.qcut(d["gap"], 10, labels=False)
    out["h3 by gap decile"] = d.groupby("q").agg(n=("ex", "size"), gap=("gap", "mean"), ex=("ex", "mean"), rel=("fex", "mean"))
    def grp(key):
        r = {}
        for k, s in d.groupby(key):
            if len(s) < 30: continue
            sl = stats.linregress(s["gap"], s["ex"])
            r[k] = dict(n=len(s), slope=sl.slope, t=sl.slope/sl.stderr,
                        lag_ex=100*s.loc[s.gap < 0, "ex"].mean(), lead_ex=100*s.loc[s.gap > 0, "ex"].mean())
        return pd.DataFrame(r).T
    out["h3 by coin"] = grp("coin")
    out["h3 by trend"] = grp("tr")
    out["h3 by agitation"] = grp("ag")
    out["h3 by year"] = grp("yr")
    d["reg"] = d["tr"] + " " + d["ag"]
    out["h3 by regime"] = grp("reg")
    return out
