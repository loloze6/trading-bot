def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    usual = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r = c.pct_change()
            raw = (c / c.shift(20) - 1) / r.rolling(20).std()
            yr = pd.to_datetime(df["timestamp"]).dt.year
            for h in H:
                for i in range(0, len(df) - h, h):
                    if df.loc[i, "regime_trend"] != "choppy" or df.loc[i, "regime_agitation"] != "calm":
                        continue
                    f = df.loc[i, "forecast"]
                    if pd.isna(f) or f == 0:
                        continue
                    ret = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, window=w, year=yr.iloc[i], h=h, f=f, raw=raw.iloc[i],
                                     ex=ret - drift[(coin, h)], ret=ret, z=(ret - drift[(coin, h)]) / usual[(coin, h)],
                                     day=str(df.loc[i, "timestamp"])[:10]))
    d = pd.DataFrame(rows)
    def summ(g):
        n = len(g)
        if n < 5:
            return pd.Series(dict(n=n))
        sl = stats.linregress(g["f"], g["ex"])
        lg = g[g.f > 0]; sh = g[g.f < 0]
        return pd.Series(dict(n=n, slope_bp=sl.slope * 1e4, t_slope=sl.slope / sl.stderr,
                              n_long=len(lg), long_ex_pct=lg.ex.mean() * 100,
                              t_long=lg.ex.mean() / (lg.ex.std() / np.sqrt(len(lg))) if len(lg) > 2 else np.nan,
                              n_short=len(sh), short_ex_pct=sh.ex.mean() * 100,
                              t_short=sh.ex.mean() / (sh.ex.std() / np.sqrt(len(sh))) if len(sh) > 2 else np.nan,
                              corr_raw=g[["raw", "ex"]].dropna().corr().iloc[0, 1]))
    out["by_horizon"] = d.groupby("h").apply(summ)
    d5 = d[d.h == 5].copy()
    out["h5_by_coin"] = d5.groupby("coin").apply(summ)
    out["h5_by_year"] = d5.groupby("year").apply(summ)
    d5["fq"] = pd.qcut(d5["f"], 6, duplicates="drop")
    out["h5_by_forecast_sextile"] = d5.groupby("fq").agg(n=("ex", "size"), ex_pct=("ex", lambda x: x.mean() * 100),
                                                          t=("ex", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))),
                                                          z=("z", "mean"))
    d10 = d[d.h == 10].copy()
    d10["fq"] = pd.qcut(d10["f"], 6, duplicates="drop")
    out["h10_by_forecast_sextile"] = d10.groupby("fq").agg(n=("ex", "size"), ex_pct=("ex", lambda x: x.mean() * 100),
                                                            t=("ex", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))))
    d5["rq"] = pd.qcut(d5["raw"], 6, duplicates="drop")
    out["h5_by_raw_sextile"] = d5.groupby("rq").agg(n=("ex", "size"), ex_pct=("ex", lambda x: x.mean() * 100),
                                                     t=("ex", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))))
    return out
