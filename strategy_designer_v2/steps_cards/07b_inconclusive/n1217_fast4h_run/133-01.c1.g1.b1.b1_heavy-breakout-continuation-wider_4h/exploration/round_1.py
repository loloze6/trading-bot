def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        grid = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            g = c[::H]
            grid += list(g[1:] / g[:-1] - 1)
        drift = np.mean(grid) if grid else np.nan
        usual = np.std(grid, ddof=1) if len(grid) > 2 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            c = b["close"].values
            f = b["forecast"].fillna(0).values
            hi = b["high"].values; lo = b["low"].values
            vol = b["volume"].values
            prev6 = pd.Series(hi).shift(1).rolling(6).max().values
            rng = pd.Series(hi - lo).shift(1).rolling(30).mean().values
            vr = vol / pd.Series(vol).shift(1).rolling(30).mean().values
            seen = set()
            low_since = 0.0
            for t in range(1, n - H):
                # bet: forecast rise >= 2 from lowest long level since last bet
                if f[t] > 0 and f[t] - low_since >= 2:
                    cell = t // H
                    low_since = f[t]
                    if cell in seen:
                        continue
                    seen.add(cell)
                    ts = pd.Timestamp(b["timestamp"].iloc[t])
                    rows.append(dict(coin=coin, win=w, year=ts.year, hour=ts.hour,
                                     day=ts.floor("D"), f=f[t],
                                     brk=(c[t] - prev6[t]) / rng[t] if rng[t] > 0 else np.nan,
                                     wick=(hi[t] - c[t]) / (hi[t] - lo[t]) if hi[t] > lo[t] else np.nan,
                                     vr=vr[t],
                                     ex=c[t + H] / c[t] - 1 - drift,
                                     ex1=c[t + 1] / c[t] - 1 - drift / 3,
                                     ex6=(c[min(t + 6, n - 1)] / c[t] - 1 - 2 * drift) if t + 6 < n else np.nan,
                                     str_=(c[t + H] / c[t] - 1 - drift) / usual,
                                     trend=b["regime_trend"].iloc[t], agit=b["regime_agitation"].iloc[t]))
                else:
                    low_since = min(low_since, max(f[t], 0))
    d = pd.DataFrame(rows)

    def tday(x):
        s = x.groupby("day")["ex"].sum()
        G = len(s)
        if G < 3: return np.nan
        m = x["ex"].sum() / G
        se = np.sqrt(((s - m) ** 2).sum() / (G - 1) / G)
        return x["ex"].mean() / (se * len(x) / G) if se > 0 else np.nan

    def summ(gb):
        return d.groupby(gb).apply(lambda x: pd.Series(dict(n=len(x), mean_ex=x["ex"].mean(), t_day=tday(x), ex6=x["ex6"].mean()))).round(5)

    out = {}
    out["overall"] = pd.Series(dict(n=len(d), mean_ex=d["ex"].mean(), t=tday(d), ex1=d["ex1"].mean(), ex6=d["ex6"].mean(),
                                    f_median=d["f"].median(), f_share_at_median=(d["f"] == d["f"].median()).mean(),
                                    f_nunique=d["f"].nunique())).round(5)
    out["forecast_desc"] = d["f"].describe().round(3)
    d["fq"] = pd.qcut(d["f"].rank(method="first"), 5, labels=False)
    d["bq"] = pd.qcut(d["brk"].rank(method="first"), 5, labels=False)
    d["vq"] = pd.qcut(d["vr"].rank(method="first"), 5, labels=False)
    d["wq"] = pd.qcut(d["wick"].rank(method="first"), 5, labels=False)
    out["by_forecast_q"] = summ("fq")
    out["by_breakout_q"] = summ("bq")
    out["by_volratio_q"] = summ("vq")
    out["by_upper_wick_q"] = summ("wq")
    out["by_trend"] = summ("trend")
    out["by_agit"] = summ("agit")
    out["by_coin"] = summ("coin")
    out["by_year"] = summ("year")
    return out
