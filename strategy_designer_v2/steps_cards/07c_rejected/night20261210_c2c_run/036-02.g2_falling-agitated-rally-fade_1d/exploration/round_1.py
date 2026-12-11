def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    H = [1, 3, 5, 7, 10]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; hi = df["high"]; lo = df["low"]
            rr = ((hi - lo) / c).rolling(30, min_periods=30).mean()
            r3 = c / c.shift(3) - 1
            sc = r3 / rr
            z = (sc - sc.rolling(60, min_periods=20).mean()) / sc.rolling(60, min_periods=20).std()
            r20 = c / c.shift(20) - 1
            vol = df["volume"]; vrel = vol / vol.rolling(30, min_periods=10).mean()
            n = len(df)
            for h in H:
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, day=str(df["timestamp"].iloc[i])[:10],
                        year=str(df["timestamp"].iloc[i])[:4],
                        trend=df["regime_trend"].iloc[i], agit=df["regime_agitation"].iloc[i],
                        sc=sc.iloc[i], z=z.iloc[i], r20=r20.iloc[i], vrel=vrel.iloc[i],
                        fwd=c.iloc[i + h] / c.iloc[i] - 1,
                        unus=c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)],
                        strength=(c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]) / usual[(coin, h)]))
    d = pd.DataFrame(rows).dropna(subset=["sc"])
    fa = d[(d.trend == "falling") & (d.agit == "agitated")]
    def tday(g):
        s = g.groupby("day")["unus"].sum()
        m = g["unus"].mean()
        se = s.std(ddof=1) * np.sqrt(len(s)) / len(g) if len(s) > 1 else np.nan
        return pd.Series(dict(n=len(g), days=len(s), mean_unus=m, t=m / se if se else np.nan,
                              mean_fwd=g["fwd"].mean(), share_up=(g["fwd"] > 0).mean(),
                              strength=g["strength"].mean()))
    # FA, by sc quintile, per horizon
    fa = fa.copy()
    fa["q"] = fa.groupby("h")["sc"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["FA_by_sc_quintile_h"] = fa.groupby(["h", "q"]).apply(tday)
    out["FA_sc_quintile_bounds_h3"] = fa[fa.h == 3].groupby("q")["sc"].agg(["min", "max"])
    # all regimes, top quintile by h
    d["q"] = d.groupby("h")["sc"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["ALL_top_bottom_q_by_h"] = d[d.q.isin([0, 4])].groupby(["h", "q"]).apply(tday)
    # FA, rises (sc>0) by coin and year, h=3 and 7
    r = fa[(fa.sc > 0) & fa.h.isin([3, 7])]
    out["FA_rise_by_coin"] = r.groupby(["h", "coin"]).apply(tday)
    out["FA_rise_by_year"] = r.groupby(["h", "year"]).apply(tday)
    # correlation of sc with fwd in FA
    cc = []
    for h in H:
        g = fa[fa.h == h]
        rho, p = stats.spearmanr(g["sc"], g["unus"])
        cc.append(dict(h=h, n=len(g), rho=rho, p=p))
    out["FA_spearman_sc_unus"] = pd.DataFrame(cc)
    return out
