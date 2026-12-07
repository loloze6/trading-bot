def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [2, 3, 4]
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            r = df["high"] - df["low"]
            mult = r / r.rolling(20, min_periods=20).mean() - 1
            c = df["close"].values
            upprev = df["close"].diff() > 0
            inreg = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            ts = pd.to_datetime(df["timestamp"])
            for h in H:
                for i in range(0, len(df) - h, h):
                    if not inreg.iloc[i] or np.isnan(mult.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, mult=mult.iloc[i], day=ts.iloc[i].normalize(),
                                     ex=c[i + h] / c[i] - 1 - drift[(coin, h)],
                                     up=bool(upprev.iloc[i]), year=ts.iloc[i].year))
    d = pd.DataFrame(rows)
    out = {}
    res = []
    for h in H:
        x = d[d.h == h]
        q80 = x.mult.quantile(0.8)
        top = x[x.mult >= q80]; rest = x[x.mult < q80]
        mid = x[(x.mult > 0) & (x.mult < q80)]
        # day-clustered t for top
        g = top.groupby("day").ex.sum()
        tday = top.ex.mean() / (np.sqrt((g - g.size and 0).pow(2).sum()) / len(top)) if len(top) else np.nan
        res.append(dict(h=h, q80=q80, n_top=len(top), ex_top=top.ex.mean(),
                        t_top=stats.ttest_1samp(top.ex, 0).statistic,
                        ex_mid_wide=mid.ex.mean(), n_mid=len(mid), ex_rest=rest.ex.mean(),
                        t_top_vs_rest=stats.ttest_ind(top.ex, rest.ex, equal_var=False).statistic,
                        ex_top_down=top[~top.up].ex.mean(), n_top_down=(~top.up).sum(),
                        ex_top_up=top[top.up].ex.mean()))
    out["top fifth by horizon"] = pd.DataFrame(res)
    x = d[d.h == 3].copy()
    q80 = x.mult.quantile(0.8)
    x["top"] = x.mult >= q80
    out["h3 top by coin"] = x.groupby(["coin", "top"]).ex.agg(["size", "mean"]).unstack()
    out["h3 top by year"] = x.groupby(["year", "top"]).ex.agg(["size", "mean"]).unstack()
    x["dec"] = pd.qcut(x.mult, 10, labels=False)
    out["h3 by decile"] = x.groupby("dec").agg(n=("ex", "size"), mult=("mult", "mean"), ex=("ex", "mean"))
    return out
