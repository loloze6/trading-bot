def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [3, 5, 10]
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(rs), np.std(rs)) if rs else (0, 1)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            ats = b["volume"] / b["trade_count"].replace(0, np.nan)
            r = ats / ats.rolling(30, min_periods=30).mean()
            tc = b["trade_count"] / b["trade_count"].rolling(30, min_periods=30).mean()
            # 3-day mean of ratios (the move's days)
            r3 = r.rolling(3).mean()
            tc3 = tc.rolling(3).mean()
            ret3 = b["close"] / b["close"].shift(3) - 1
            ts = pd.to_datetime(b["timestamp"])
            for h in H:
                for i in range(0, len(c) - h, h):
                    if np.isnan(ret3.iloc[i]) or np.isnan(r3.iloc[i]) or np.isnan(tc3.iloc[i]):
                        continue
                    s = np.sign(ret3.iloc[i])
                    if s == 0:
                        continue
                    fr = c[i + h] / c[i] - 1
                    m, sd = drift[(coin, h)]
                    rows.append(dict(coin=coin, win=w, h=h, day=ts.iloc[i].normalize(),
                                     year=ts.iloc[i].year, sign=s, r3=r3.iloc[i], tc3=tc3.iloc[i],
                                     absret3=abs(ret3.iloc[i]),
                                     sx=s * (fr - m), sxs=s * (fr - m) / sd,
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    df["lr"] = np.log(df["r3"])
    df["ltc"] = np.log(df["tc3"])
    df["crowd"] = df["ltc"] - df["lr"]  # high: many trades, small size

    def summ(g):
        n = len(g)
        m = g["sx"].mean()
        cnt = g.groupby("day").size()
        d = g.groupby("day")["sx"].sum()
        se = np.sqrt((d - cnt * m).pow(2).sum()) / n
        return pd.Series(dict(n=n, days=len(d), mean_pct=100 * m, median_pct=100 * g["sx"].median(),
                              t=m / se if se > 0 else np.nan, strength=g["sxs"].mean(),
                              share_pos=(g["sx"] > 0).mean()))

    def slope(g, x):
        if len(g) < 20:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        res = stats.linregress(g[x], g["sxs"])
        return pd.Series(dict(n=len(g), slope=res.slope, t=res.slope / res.stderr))

    out = {}
    out["slope_sxs_on_logr3_by_h"] = df.groupby("h").apply(lambda g: slope(g, "lr"))
    out["slope_sxs_on_crowd_by_h"] = df.groupby("h").apply(lambda g: slope(g, "crowd"))
    out["slope_sxs_on_logtc3_by_h"] = df.groupby("h").apply(lambda g: slope(g, "ltc"))
    D5 = df[df.h == 5].copy()
    D5["cq"] = pd.qcut(D5["crowd"], 5, labels=False)
    out["h5_by_crowd_quintile"] = D5.groupby("cq").apply(summ)
    out["h5_by_crowd_quintile_side"] = D5.groupby(["cq", "sign"]).apply(summ)
    out["h5_crowd_slope_by_side"] = D5.groupby("sign").apply(lambda g: slope(g, "crowd"))
    out["h5_crowd_slope_by_year"] = D5.groupby("year").apply(lambda g: slope(g, "crowd"))
    out["h5_crowd_slope_by_coin"] = D5.groupby("coin").apply(lambda g: slope(g, "crowd"))
    out["h5_crowd_slope_by_trend"] = D5.groupby("trend").apply(lambda g: slope(g, "crowd"))
    out["h5_crowd_slope_by_agit"] = D5.groupby("agit").apply(lambda g: slope(g, "crowd"))
    top = D5[D5.cq == 4]
    out["h5_top_crowd_by_year"] = top.groupby("year").apply(summ)
    out["h5_top_crowd_by_coin"] = top.groupby("coin").apply(summ)
    D10 = df[df.h == 10].copy()
    D10["cq"] = pd.qcut(D10["crowd"], 5, labels=False)
    out["h10_by_crowd_quintile"] = D10.groupby("cq").apply(summ)
    return out
