def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    H = [1, 3, 7, 14]
    drift, usual = {}, {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(df)
            fa = ((df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")).values
            yr = pd.to_datetime(df["timestamp"]).dt.year.values
            r1 = np.r_[np.nan, c[1:] / c[:-1] - 1]
            r5 = np.full(n, np.nan); r5[5:] = c[5:] / c[:-5] - 1
            f = df["forecast"].abs().values
            for h in H:
                for i in range(0, n - h, h):
                    if not fa[i] or f[i] == 0:
                        continue
                    ret = c[i + h] / c[i] - 1
                    path_min = c[i:i + h + 1].min() / c[i] - 1
                    rows.append(dict(coin=coin, w=w, year=yr[i], h=h, f=f[i], r1=r1[i], r5=r5[i],
                                     ex=ret - drift[(coin, h)], tot=ret, mn=path_min,
                                     st=(ret - drift[(coin, h)]) / usual[(coin, h)]))
    d = pd.DataFrame(rows)
    d["fhalf"] = d.groupby("h")["f"].transform(lambda s: (s.rank(method="first") > len(s) / 2).astype(int))
    out["h_by_fhalf"] = d.groupby(["h", "fhalf"]).agg(n=("ex", "size"), ex=("ex", "mean"),
                                                     tot=("tot", "mean"), st=("st", "mean"),
                                                     share_down=("tot", lambda s: (s < 0).mean()))
    d7 = d[d.h == 7].copy()
    d7["r1s"] = np.sign(d7["r1"])
    d7["r5s"] = np.sign(d7["r5"])
    out["h7_fhalf_r1s"] = d7.groupby(["fhalf", "r1s"]).agg(n=("ex", "size"), ex=("ex", "mean"), tot=("tot", "mean"))
    out["h7_fhalf_r5s"] = d7.groupby(["fhalf", "r5s"]).agg(n=("ex", "size"), ex=("ex", "mean"), tot=("tot", "mean"))
    out["h7_by_coin_fhalf"] = d7.groupby(["coin", "fhalf"]).agg(n=("ex", "size"), ex=("ex", "mean"))
    out["h7_by_window"] = d7.groupby("w").agg(n=("ex", "size"), f=("f", "mean"), ex=("ex", "mean"))
    out["h7_mean_path_min"] = d7.groupby("fhalf").agg(mn=("mn", "mean"), tot=("tot", "mean"))
    # 1 day vs 7 day: brief's own falsifier, is the coin lower at 7d than at 1d?
    out["h7_ex_t"] = pd.Series(dict(n=len(d7), mean_ex=d7.ex.mean(), t=stats.ttest_1samp(d7.ex, 0).statistic,
                                    median_tot=d7.tot.median(), share_down=(d7.tot < 0).mean()))
    return out
