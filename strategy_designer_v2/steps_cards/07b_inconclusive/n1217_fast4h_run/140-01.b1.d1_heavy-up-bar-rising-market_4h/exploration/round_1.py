def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in bars.items():
        # coin drift per horizon on non-overlapping grid
        for H in (3, 6, 12, 18):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - H, H)
                rs.extend(c[idx + H] / c[idx] - 1)
            drift[(coin, H)] = np.mean(rs) if rs else np.nan
            usual[(coin, H)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; v = b["volume"].values.astype(float)
            n = len(b)
            vm = pd.Series(v).shift(1).rolling(30).mean().values
            ratio = v / vm
            up = np.r_[np.nan, c[1:] / c[:-1] - 1]
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n, 6):
                # first qualifying bar in grid cell i..i+5 (signal read once per cell)
                for j in range(i, min(i + 6, n)):
                    if up[j] > 0 and ratio[j] >= 1.5 and np.isfinite(ratio[j]):
                        rec = dict(coin=coin, w=w, ratio=ratio[j], ret1=up[j],
                                   trend=b["regime_trend"].iat[j], agit=b["regime_agitation"].iat[j],
                                   year=ts.iat[j].year, hour=ts.iat[j].hour, day=ts.iat[j].floor("D"))
                        for H in (3, 6, 12, 18):
                            if j + H < n:
                                rec[f"u{H}"] = c[j + H] / c[j] - 1 - drift[(coin, H)]
                                rec[f"s{H}"] = rec[f"u{H}"] / usual[(coin, H)]
                        rows.append(rec)
                        break
    df = pd.DataFrame(rows)
    def tday(s, d):
        x = pd.DataFrame({"u": s, "d": d}).dropna()
        g = x.groupby("d")["u"].sum()
        D = len(g)
        if D < 3: return np.nan
        se = np.sqrt((g - g.mean() * 0).pow(2).sum() * D / (D - 1)) / len(x)
        return x["u"].mean() / se
    def summ(sub):
        out = {"n": len(sub), "days": sub["day"].nunique()}
        for H in (3, 6, 12, 18):
            out[f"mean_u{H}"] = sub[f"u{H}"].mean()
            out[f"t_u{H}"] = tday(sub[f"u{H}"], sub["day"])
        out["strength6"] = sub["s6"].mean()
        return pd.Series(out)
    res = {}
    res["by_trend"] = df.groupby("trend").apply(summ)
    r = df[df.trend == "rising"].copy()
    res["rising_by_agit"] = r.groupby("agit").apply(summ)
    r["rq"] = pd.qcut(r["ratio"], 5, labels=False)
    res["rising_by_ratio_q"] = r.groupby("rq").apply(summ)
    r["bq"] = pd.qcut(r["ret1"], 5, labels=False)
    res["rising_by_barret_q"] = r.groupby("bq").apply(summ)
    res["rising_by_coin"] = r.groupby("coin").apply(summ)
    res["rising_by_year"] = r.groupby("year").apply(summ)
    res["rising_by_hour"] = r.groupby("hour").apply(summ)
    res["all_by_ratio_q"] = df.assign(rq=pd.qcut(df["ratio"], 5, labels=False)).groupby("rq").apply(summ)
    res["all_by_trend_agit"] = df.groupby(["trend", "agit"]).apply(summ)
    return res
