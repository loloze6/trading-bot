import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float)
            n = len(b)
            fa = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            # age of current falling-agitated stretch within window
            age = np.zeros(n)
            for i in range(n):
                age[i] = age[i-1] + 1 if (fa[i] and i > 0) else (1 if fa[i] else 0)
            fall = b["regime_trend"].eq("falling").values
            fage = np.zeros(n)
            for i in range(n):
                fage[i] = fage[i-1] + 1 if (fall[i] and i > 0) else (1 if fall[i] else 0)
            hi = pd.Series(c).cummax().values
            dd = c / hi - 1
            r20 = pd.Series(c).pct_change(20).values
            lo = pd.Series(c).rolling(20, min_periods=5).min().values
            off_low = c / lo - 1
            for h in (1, 3, 5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ret=c[i+h]/c[i]-1, fa=fa[i],
                                     age=age[i], fage=fage[i], fc=b["forecast"].iloc[i],
                                     dd=dd[i], r20=r20[i], offlow=off_low[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     day=str(pd.Timestamp(b["timestamp"].iloc[i]).date())))
    d = pd.DataFrame(rows)
    d["ex"] = d["ret"] - d.groupby(["coin", "h"])["ret"].transform("mean")
    out = {}
    fa = d[d.fa]
    def slope(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10 or g[x].std() == 0: return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan))
        r = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=r.slope, t=r.slope / r.stderr, mean_ex=g["ex"].mean(),
                              t_mean=g["ex"].mean() / (g["ex"].std() / np.sqrt(len(g)))))
    out["slope_on_FAage_by_h"] = fa.groupby("h").apply(lambda g: slope(g, "age"))
    out["slope_on_forecast_by_h"] = fa.groupby("h").apply(lambda g: slope(g, "fc"))
    out["slope_on_drawdown_by_h"] = fa.groupby("h").apply(lambda g: slope(g, "dd"))
    out["slope_on_r20_by_h"] = fa.groupby("h").apply(lambda g: slope(g, "r20"))
    out["slope_on_offlow_by_h"] = fa.groupby("h").apply(lambda g: slope(g, "offlow"))
    f5 = fa[fa.h == 5].copy()
    f5["age_q"] = pd.qcut(f5["age"], 4, duplicates="drop").astype(str)
    out["h5_by_age_quartile"] = f5.groupby("age_q")["ex"].agg(["count", "mean", "median"])
    f5["r20_q"] = pd.qcut(f5["r20"], 4, duplicates="drop").astype(str)
    out["h5_by_r20_quartile"] = f5.groupby("r20_q")["ex"].agg(["count", "mean", "median"])
    f10 = fa[fa.h == 10].copy()
    f10["r20_q"] = pd.qcut(f10["r20"], 4, duplicates="drop").astype(str)
    out["h10_by_r20_quartile"] = f10.groupby("r20_q")["ex"].agg(["count", "mean", "median"])
    out["h5_by_coin"] = f5.groupby("coin")["ex"].agg(["count", "mean"])
    out["h5_by_year"] = f5.groupby("year")["ex"].agg(["count", "mean"])
    out["h5_by_window"] = f5.groupby("w")["ex"].agg(["count", "mean"])
    out["h5_raw_ret_FA"] = f5["ret"].agg(["count", "mean", "median"])
    return out
