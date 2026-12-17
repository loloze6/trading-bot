def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 10
    drift, usual = {}, {}
    for coin, ws in data["bars"].items():
        rets = []
        for w, b in ws.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                rets.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(rets); usual[coin] = np.std(rets)

    def pivots(arr, side, kind):
        n = len(arr); piv = np.zeros(n, bool)
        for i in range(side, n - side):
            seg = arr[i - side:i + side + 1]
            if kind == "low" and arr[i] == seg.min(): piv[i] = True
            if kind == "high" and arr[i] == seg.max(): piv[i] = True
        return piv

    rows, daily = [], []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; lo = b["low"].values; hi = b["high"].values
            n = len(b)
            pl = pivots(lo, 2, "low"); ph = pivots(hi, 2, "high")
            ts = pd.to_datetime(b["timestamp"])
            r1 = pd.Series(c).pct_change().values
            vol20 = pd.Series(r1).rolling(20).std().values
            for i in range(0, n - H, H):
                # pivots confirmed by bar i: pivot index <= i-2, within past 90 bars
                idx = np.arange(max(0, i - 90), i - 1)
                lows = lo[idx][pl[idx]]; highs = hi[idx][ph[idx]]
                # break of low: nearest swing low above close
                above = lows[lows > c[i]]
                tl = 0; dl = np.nan
                if len(above):
                    lvl = above.min()
                    tl = int(np.sum(np.abs(lows / lvl - 1) <= 0.02))
                    dl = (lvl - c[i]) / lvl
                below = highs[highs < c[i]]
                th = 0; dh = np.nan
                if len(below):
                    lvl = below.max()
                    th = int(np.sum(np.abs(highs / lvl - 1) <= 0.02))
                    dh = (c[i] - lvl) / lvl
                fr = c[i + H] / c[i] - 1
                rows.append(dict(coin=coin, w=w, day=ts.iloc[i].normalize(), fwd=fr,
                                 ex=fr - drift[coin], z=(fr - drift[coin]) / usual[coin],
                                 tl=tl, dl=dl, th=th, dh=dh, vol=vol20[i],
                                 trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
            # daily, one-day
            nr = np.r_[c[1:] / c[:-1] - 1, np.nan]
            daily.append(pd.DataFrame(dict(r1=r1, nr=nr, wd=ts.dt.dayofweek.values,
                                           volz=r1 / vol20, trend=b["regime_trend"].values,
                                           agit=b["regime_agitation"].values)))
    d = pd.DataFrame(rows)
    def summ(g):
        if len(g) < 3:
            return pd.Series(dict(n=len(g), mean_ex=g["ex"].mean(), mean_z=np.nan, t_day=np.nan, days=np.nan))
        s = g.groupby("day")["ex"].sum()
        t = g["ex"].mean() / (s.std(ddof=1) * np.sqrt(len(s)) / len(g)) if len(s) > 1 else np.nan
        return pd.Series(dict(n=len(g), mean_ex=g["ex"].mean(), mean_z=g["z"].mean(), t_day=t, days=len(s)))
    out = {}
    out["broken low: by touches (0=no level above)"] = d.assign(k=d.tl.clip(upper=5)).groupby("k").apply(summ)
    out["broken high: by touches"] = d.assign(k=d.th.clip(upper=5)).groupby("k").apply(summ)
    bl = d[d.tl >= 1].dropna(subset=["dl"])
    out["broken low depth quintile"] = bl.assign(q=pd.qcut(bl.dl, 5, labels=False, duplicates="drop")).groupby("q").apply(summ)
    bh = d[d.th >= 1].dropna(subset=["dh"])
    out["broken high depth quintile"] = bh.assign(q=pd.qcut(bh.dh, 5, labels=False, duplicates="drop")).groupby("q").apply(summ)
    out["broken low (tl>=3) by regime"] = d[d.tl >= 3].groupby(["trend", "agit"]).apply(summ)
    out["broken low (tl 1-2) by regime"] = d[d.tl.between(1, 2)].groupby(["trend", "agit"]).apply(summ)
    out["slope ex on tl (tl>=1)"] = pd.Series(stats.linregress(bl.tl, bl.ex)._asdict())
    dd = pd.concat(daily).dropna()
    out["1d next return by weekday (bps, t)"] = dd.groupby("wd")["nr"].agg(n="size", bps=lambda x: x.mean() * 1e4,
                                                                         t=lambda x: x.mean() / x.std() * np.sqrt(len(x)))
    dd["q"] = pd.qcut(dd.volz, 5, labels=False)
    out["1d next after vol-scaled day move quintile"] = dd.groupby("q")["nr"].agg(n="size", bps=lambda x: x.mean() * 1e4,
                                                                               t=lambda x: x.mean() / x.std() * np.sqrt(len(x)))
    out["1d next after big down day by regime"] = dd[dd.q == 0].groupby(["trend", "agit"])["nr"].agg(
        n="size", bps=lambda x: x.mean() * 1e4, t=lambda x: x.mean() / x.std() * np.sqrt(len(x)))
    return out
