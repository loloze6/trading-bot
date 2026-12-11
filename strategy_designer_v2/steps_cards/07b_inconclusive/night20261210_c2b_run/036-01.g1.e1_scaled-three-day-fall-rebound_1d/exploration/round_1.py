def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            sd = r1.rolling(30).std()
            z = (c / c.shift(3) - 1) / (sd * np.sqrt(3))
            inreg = (df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")
            for h in H:
                fwd = c.shift(-h) / c - 1
                for i in range(0, len(df) - h, h):
                    if not inreg.iloc[i] or pd.isna(z.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, win=w, h=h, f=df["forecast"].iloc[i], z=z.iloc[i],
                                     ex=fwd.iloc[i] - drift[(coin, h)], tot=fwd.iloc[i],
                                     year=pd.Timestamp(df["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    out = {}
    def slope(sub, x):
        if len(sub) < 10:
            return (len(sub), np.nan, np.nan)
        r = stats.linregress(sub[x], sub["ex"])
        return (len(sub), r.slope, r.slope / r.stderr)
    # by horizon: slope on forecast (f>0) and on -z among falls, and all in regime
    t = []
    for h in H:
        s = d[d.h == h]
        a = slope(s[s.f > 0], "f")
        fall = s[s.z < 0].copy(); fall["nz"] = -fall["z"]
        b = slope(fall, "nz")
        s2 = s.copy(); s2["nz"] = -s2["z"]
        c_ = slope(s2, "nz")
        t.append(dict(h=h, n_f=a[0], slope_f=a[1], t_f=a[2], n_fall=b[0], t_fall=b[2],
                      n_all=c_[0], t_all=c_[2],
                      mean_ex_fall=fall["ex"].mean(), t_mean_fall=stats.ttest_1samp(fall["ex"], 0).statistic))
    out["by_horizon"] = pd.DataFrame(t)
    s = d[d.h == 5].copy()
    s["q"] = pd.qcut(-s["z"], 5, labels=False)
    out["h5_by_fall_quintile"] = s.groupby("q").agg(n=("ex", "size"), z_mean=("z", "mean"),
                                                    ex=("ex", "mean"), tot=("tot", "mean"))
    out["h5_fpos_by_coin"] = s[s.f > 0].groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"),
                                                         corr=("ex", lambda x: np.nan))
    cc = []
    for coin, g in s[s.f > 0].groupby("coin"):
        a = slope(g, "f"); cc.append(dict(coin=coin, n=a[0], slope=a[1], t=a[2], ex=g.ex.mean()))
    out["h5_fpos_slope_by_coin"] = pd.DataFrame(cc)
    yy = []
    for y, g in s[s.f > 0].groupby("year"):
        a = slope(g, "f"); yy.append(dict(year=y, n=a[0], slope=a[1], t=a[2], ex=g.ex.mean()))
    out["h5_fpos_by_year"] = pd.DataFrame(yy)
    s10 = d[d.h == 10].copy()
    s10["q"] = pd.qcut(-s10["z"], 5, labels=False)
    out["h10_by_fall_quintile"] = s10.groupby("q").agg(n=("ex", "size"), z_mean=("z", "mean"), ex=("ex", "mean"))
    return out
