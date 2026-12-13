def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    usual = {}
    H = [1, 3, 5, 10]
    # coin drift per horizon over all windows, non-overlapping
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    for coin, wins in bars.items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            hi30 = c.rolling(30, min_periods=30).max()
            prox = c / hi30 - 1  # 0 at high, negative below
            ret1 = c.pct_change()
            ret5p = c / c.shift(5) - 1
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            fa = (df["regime_trend"] == "falling") & (df["regime_agitation"] == "agitated")
            down = df["close"] < df["open"]
            n = len(df)
            for h in H:
                for i in range(0, n - h, h):
                    if not fa.iloc[i] or np.isnan(prox.iloc[i]):
                        continue
                    r = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, day=day.iloc[i], year=day.iloc[i].year,
                                     prox=prox.iloc[i], down=bool(down.iloc[i]), r1=ret1.iloc[i],
                                     r5p=ret5p.iloc[i], ret=r, adj=r - drift[(coin, h)],
                                     strength=(r - drift[(coin, h)]) / usual[(coin, h)],
                                     fc=df["forecast"].iloc[i]))
    d = pd.DataFrame(rows)
    out = {}
    def tday(x, g):
        s = x.groupby(g).sum()
        n = len(s)
        return x.mean() / (s.std(ddof=1) * np.sqrt(n) / len(x)) if n > 2 else np.nan
    # by horizon, proximity tercile (pooled), down/up
    d["pq"] = d.groupby("h")["prox"].transform(lambda x: pd.qcut(x, 3, labels=["far", "mid", "near"]))
    t = d.groupby(["h", "down", "pq"]).agg(n=("adj", "size"), adj_mean=("adj", "mean"),
                                            ret_mean=("ret", "mean"), strength=("strength", "mean"),
                                            share_up=("ret", lambda x: (x > 0).mean()))
    out["by_h_down_prox"] = t.round(4)
    # correlation slope of adj on prox per h, day-aggregated t on residual not trivial: report spearman
    res = []
    for h in H:
        for dn in [True, False, None]:
            s = d[d.h == h] if dn is None else d[(d.h == h) & (d.down == dn)]
            rho, p = stats.spearmanr(s["prox"], s["adj"])
            sl = stats.linregress(s["prox"], s["adj"])
            res.append(dict(h=h, down=str(dn), n=len(s), days=s["day"].nunique(), rho=rho,
                            slope=sl.slope, slope_t=sl.slope / sl.stderr,
                            adj_mean=s["adj"].mean(), adj_t_day=tday(s["adj"], s["day"])))
    out["slope_prox"] = pd.DataFrame(res).round(4)
    s3 = d[d.h == 3]
    out["h3_by_coin"] = s3.groupby("coin").agg(n=("adj", "size"), adj=("adj", "mean"),
        rho=("adj", lambda x: stats.spearmanr(s3.loc[x.index, "prox"], x)[0])).round(4)
    out["h3_by_year"] = s3.groupby("year").agg(n=("adj", "size"), adj=("adj", "mean"),
        prox=("prox", "mean")).round(4)
    out["h3_by_window"] = s3.groupby("w").agg(n=("adj", "size"), adj=("adj", "mean")).round(4)
    # prior 5-day return quintile
    s5 = d[d.h == 3].copy()
    s5["r5q"] = pd.qcut(s5["r5p"], 4, labels=False)
    out["h3_by_prior5d"] = s5.groupby("r5q").agg(n=("adj", "size"), r5p=("r5p", "mean"),
        adj=("adj", "mean"), prox=("prox", "mean")).round(4)
    s5["r1q"] = pd.qcut(s5["r1"], 4, labels=False)
    out["h3_by_r1"] = s5.groupby("r1q").agg(n=("adj", "size"), r1=("r1", "mean"),
        adj=("adj", "mean")).round(4)
    out["drift"] = pd.Series({f"{k[0]}_{k[1]}": v for k, v in drift.items() if k[1] == 3}).round(4)
    return out
