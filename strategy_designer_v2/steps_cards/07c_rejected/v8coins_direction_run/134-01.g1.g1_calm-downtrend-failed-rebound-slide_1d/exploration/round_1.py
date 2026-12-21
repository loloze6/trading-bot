def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        allr = {5: [], 10: [], 20: []}
        for w, df in wins.items():
            df = df.sort_values("timestamp").reset_index(drop=True)
            c = df["close"].values
            n = len(c)
            for h in allr:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
            r = pd.Series(c).pct_change()
            sd = r.rolling(20, min_periods=20).std()
            for t in range(23, n):
                fz = r.iloc[t - 2] / sd.iloc[t - 3] if sd.iloc[t - 3] > 0 else np.nan
                rec = dict(coin=coin, win=w, t=t, ts=df["timestamp"].iloc[t],
                           year=pd.Timestamp(df["timestamp"].iloc[t]).year,
                           trend=df["regime_trend"].iloc[t], agit=df["regime_agitation"].iloc[t],
                           fz=fz, slide=(c[t] / c[t - 2] - 1) / (sd.iloc[t - 3] * np.sqrt(2)),
                           fz0=r.iloc[t] / sd.iloc[t - 1] if sd.iloc[t - 1] > 0 else np.nan,
                           trend0=df["regime_trend"].iloc[t], agit0=df["regime_agitation"].iloc[t])
                for h in (2, 5, 10, 20):
                    rec[f"f{h}"] = c[t + h] / c[t] - 1 if t + h < n else np.nan
                rows.append(rec)
        drift[coin] = {h: np.mean(v) if v else 0 for h, v in allr.items()}
    d = pd.DataFrame(rows)
    for h in (5, 10, 20):
        d[f"x{h}"] = d[f"f{h}"] - d["coin"].map(lambda k: drift[k][h])
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")

    def tstat(s, days):
        g = pd.DataFrame({"v": s.values, "d": days.values}).dropna().groupby("d")["v"].sum()
        nd = len(g); N = s.notna().sum()
        if nd < 3: return (np.nan, N, nd)
        m = s.mean(); se = g.std(ddof=1) * np.sqrt(nd) / N
        return (round(m * 100, 3), N, nd, round(m / se, 2))

    def space(x, gap=10):
        keep = []
        for (cn, w), g in x.sort_values("t").groupby(["coin", "win"]):
            last = -999
            for idx, tt in zip(g.index, g["t"]):
                if tt - last >= gap:
                    keep.append(idx); last = tt
        return x.loc[keep]

    out = {}
    fc = d[(d.trend == "falling") & (d.agit == "calm")]
    sf = space(fc[fc.fz <= -2])
    res = []
    for lab, m in [("all", sf.index == sf.index), ("bounce slide>0", sf.slide > 0),
                   ("slide 0..-1", (sf.slide <= 0) & (sf.slide > -1)), ("slide<-1", sf.slide <= -1)]:
        s = sf[m]
        for h in (5, 10, 20):
            res.append([lab, h] + list(tstat(s[f"x{h}"], s["day"])))
    out["fallcalm sharp fall +2d, excess ret (pct,N,days,t)"] = pd.DataFrame(res)
    # grading by fall size
    res = []
    for lab, m in [("fz -2..-2.5", sf.fz > -2.5), ("fz -2.5..-3.5", (sf.fz <= -2.5) & (sf.fz > -3.5)), ("fz<-3.5", sf.fz <= -3.5)]:
        s = sf[m]
        for h in (10, 20):
            res.append([lab, h] + list(tstat(s[f"x{h}"], s["day"])))
    out["by fall size"] = pd.DataFrame(res)
    # entry on fall day itself
    f0 = d[(d.trend0 == "falling") & (d.agit0 == "calm")]
    res = []
    for lab, m in [("no fall fz0>-1", f0.fz0 > -1), ("fz0 -1..-2", (f0.fz0 <= -1) & (f0.fz0 > -2)),
                   ("fz0 -2..-3", (f0.fz0 <= -2) & (f0.fz0 > -3)), ("fz0<-3", f0.fz0 <= -3)]:
        s = space(f0[m])
        for h in (2, 5, 10, 20):
            col = f"x{h}" if h != 2 else "f2"
            res.append([lab, h] + list(tstat(s[col], s["day"])))
    out["entry fall day, falling calm, by fall z"] = pd.DataFrame(res)
    # other regimes, sharp fall +2
    res = []
    for (tr, ag), g in d[d.fz <= -2].groupby(["trend", "agit"]):
        s = space(g)
        res.append([tr, ag] + list(tstat(s["x10"], s["day"])))
    out["sharp fall +2d by regime x10"] = pd.DataFrame(res)
    # by coin and year
    res = []
    for k, g in sf.groupby("coin"):
        res.append([k] + list(tstat(g["x10"], g["day"])))
    for k, g in sf.groupby("year"):
        res.append([str(k)] + list(tstat(g["x10"], g["day"])))
    out["fallcalm by coin/year x10"] = pd.DataFrame(res)
    # two-day slide without sharp fall
    ns = space(fc[(fc.fz > -1) & (fc.slide <= -1)])
    out["slide<-1 no sharp fall"] = pd.DataFrame([[h] + list(tstat(ns[f"x{h}"], ns["day"])) for h in (5, 10, 20)])
    base = space(fc)
    out["falling calm all bars"] = pd.DataFrame([[h] + list(tstat(base[f"x{h}"], base["day"])) for h in (5, 10, 20)])
    return out
