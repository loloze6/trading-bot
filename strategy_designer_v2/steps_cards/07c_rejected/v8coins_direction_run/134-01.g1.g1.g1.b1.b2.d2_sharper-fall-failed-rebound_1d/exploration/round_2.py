def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = (3, 5, 10, 20)
    drift, usual = {}, {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values.astype(float)
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 2 else np.nan
    rows = []
    allfc = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            c = df["close"].values.astype(float)
            f = df["forecast"].fillna(0).values.astype(float)
            n = len(c)
            r = np.r_[np.nan, c[1:] / c[:-1] - 1]
            sd = pd.Series(r).rolling(20, min_periods=15).std().values
            ts = pd.to_datetime(df["timestamp"])
            fc = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "calm")).values
            ref = 0.0
            seen = {h: set() for h in H}
            for i in range(n):
                a = -f[i] if f[i] < 0 else 0.0
                bet = False
                if a <= 0:
                    ref = 0.0
                elif a - ref >= 2:
                    bet = True; ref = a
                else:
                    ref = min(ref, a)
                feats = dict(coin=coin, w=w, i=i, year=ts.iloc[i].year, af=a,
                             zf=(r[i-2]/sd[i-2]) if i >= 2 and sd[i-2] > 0 else np.nan,
                             sl=((c[i]/c[i-2]-1)/sd[i-2]) if i >= 2 and sd[i-2] > 0 else np.nan,
                             r5=((c[i]/c[i-5]-1)/sd[i]) if i >= 5 and sd[i] > 0 else np.nan,
                             r20=(c[i]/c[i-20]-1) if i >= 20 else np.nan)
                for h in H:
                    feats[f"s{h}"] = -((c[i+h]/c[i]-1) - drift[(coin, h)]) if i + h < n else np.nan
                    feats[f"z{h}"] = feats[f"s{h}"] / usual[(coin, h)] if i + h < n else np.nan
                if bet:
                    for h in H:
                        cell = i // h
                        if i + h < n and cell not in seen[h]:
                            seen[h].add(cell)
                            rows.append(dict(feats, h=h, day=ts.iloc[i].normalize()))
                if fc[i] and i % 10 == 0 and i + 10 < n:
                    allfc.append(feats)
    d = pd.DataFrame(rows)
    out = {}

    def clus_t(x, days):
        s = pd.Series(x.values, index=days.values).groupby(level=0).sum()
        m = x.sum() / len(x)
        dev = (pd.Series((x - m).values, index=days.values).groupby(level=0).sum())
        se = np.sqrt((dev ** 2).sum()) / len(x)
        return m / se, len(s)

    res = {}
    for h in H:
        g = d[d.h == h].dropna(subset=[f"s{h}"])
        t, nd = clus_t(g[f"s{h}"], g["day"])
        sl = stats.linregress(g.af, g[f"s{h}"])
        sl2 = stats.linregress(-g.sl, g[f"s{h}"])
        sl3 = stats.linregress(-g.zf, g[f"s{h}"])
        res[h] = dict(n=len(g), days=nd, mean_short_unusual=g[f"s{h}"].mean(), t_day=t,
                      strength=g[f"z{h}"].mean(),
                      slope_af_t=sl.slope / sl.stderr, slope_negslide_t=sl2.slope / sl2.stderr,
                      slope_negzfall_t=sl3.slope / sl3.stderr)
    out["cases_by_horizon"] = pd.DataFrame(res).T
    g = d[d.h == 10].dropna(subset=["s10"])
    out["c10_by_coin"] = g.groupby("coin")["s10"].agg(["count", "mean"])
    out["c10_by_year"] = g.groupby("year")["s10"].agg(["count", "mean"])
    out["c10_by_af_q"] = g.groupby(pd.qcut(g.af, 4, duplicates="drop"))["s10"].agg(["count", "mean"])
    out["c10_by_slide_q"] = g.groupby(pd.qcut(g.sl, 4, duplicates="drop"))["s10"].agg(["count", "mean"])
    out["c10_by_zfall_q"] = g.groupby(pd.qcut(g.zf, 4, duplicates="drop"))["s10"].agg(["count", "mean"])
    out["c10_by_r20_q"] = g.groupby(pd.qcut(g.r20, 4, duplicates="drop"))["s10"].agg(["count", "mean"])
    g5 = d[d.h == 5].dropna(subset=["s5"])
    out["c5_by_slide_q"] = g5.groupby(pd.qcut(g5.sl, 4, duplicates="drop"))["s5"].agg(["count", "mean"])
    a = pd.DataFrame(allfc).dropna(subset=["s10", "r5", "sl", "r20"])
    for col in ("sl", "r5", "zf", "r20"):
        aa = a.dropna(subset=[col])
        s = stats.linregress(-aa[col], aa.s10)
        out[f"fcgrid10_slope_on_neg_{col}"] = f"slope {s.slope:.4f} t {s.slope/s.stderr:.2f} n {len(aa)}"
    out["fcgrid10_by_r5_q"] = a.groupby(pd.qcut(a.r5, 4, duplicates="drop"))["s10"].agg(["count", "mean"])
    out["fcgrid10_by_coin"] = a.groupby("coin")["s10"].agg(["count", "mean"])
    return out
