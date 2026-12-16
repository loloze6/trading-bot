import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in (1, 3, 5, 10)}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            for h in allr:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        drift[coin] = {h: np.mean(v) for h, v in allr.items()}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            dret = c.pct_change()
            down = (dret < 0).astype(float)
            dvs = (v * down).rolling(10).sum() / v.rolling(10).sum()
            ret10 = c / c.shift(10) - 1
            z = (dvs - dvs.rolling(60, min_periods=20).mean()) / dvs.rolling(60, min_periods=20).std()
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            n = len(b)
            for h in (1, 3, 5, 10):
                for i in range(0, n - h, h):
                    if not rc.iloc[i] or not (ret10.iloc[i] > 0) or np.isnan(dvs.iloc[i]):
                        continue
                    r = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, win=w, year=yr.iloc[i], day=day.iloc[i], h=h,
                                     share=dvs.iloc[i], z=z.iloc[i], fc=b["forecast"].iloc[i],
                                     ret10=ret10.iloc[i], ex=r - drift[coin][h], tot=r))
    d = pd.DataFrame(rows)
    out = {}
    def slope_t(g, x):
        g = g.dropna(subset=[x, "ex"])
        if len(g) < 10: return pd.Series(dict(n=len(g)))
        s = stats.linregress(g[x], g["ex"])
        return pd.Series(dict(n=len(g), slope=s.slope, t=s.slope / s.stderr, mean_ex=g["ex"].mean(),
                              t_mean=g["ex"].mean() / (g["ex"].std() / np.sqrt(len(g)))))
    out["by horizon, raw share"] = d.groupby("h").apply(lambda g: slope_t(g, "share"))
    out["by horizon, z"] = d.groupby("h").apply(lambda g: slope_t(g, "z"))
    d3 = d[d.h == 3].copy()
    out["h3 by coin raw share"] = d3.groupby("coin").apply(lambda g: slope_t(g, "share"))
    out["h3 by year raw share"] = d3.groupby("year").apply(lambda g: slope_t(g, "share"))
    d3["q"] = pd.qcut(d3["share"], 4, labels=False)
    out["h3 by share quartile"] = d3.groupby("q").agg(n=("ex", "size"), share=("share", "mean"),
                                                      mean_ex=("ex", "mean"), mean_tot=("tot", "mean"),
                                                      up=("tot", lambda x: (x > 0).mean()))
    d3["r10q"] = pd.qcut(d3["ret10"], 3, labels=False)
    out["h3 by ret10 tercile"] = d3.groupby("r10q").apply(lambda g: slope_t(g, "share"))
    for h in (1, 5, 10):
        dh = d[d.h == h].copy()
        dh["q"] = pd.qcut(dh["share"], 4, labels=False)
        out[f"h{h} by share quartile"] = dh.groupby("q").agg(n=("ex", "size"), mean_ex=("ex", "mean"),
                                                             up=("tot", lambda x: (x > 0).mean()))
    return out
