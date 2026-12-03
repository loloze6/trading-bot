import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    bars = data["bars"]
    out = {}
    rows = []
    for coin, wins in bars.items():
        means = {}
        for h in [3, 5]:
            rets = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rets += list(c[idx + h] / c[idx] - 1)
            means[h] = np.mean(rets)
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            sd = r1.rolling(30).std()
            ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            for L in [3, 5, 10]:
                sc = (c / c.shift(L) - 1) / (sd * np.sqrt(L))
                for h in [3, 5]:
                    fwd = c.shift(-h) / c - 1
                    for i in np.arange(0, len(df) - h, h):
                        if not ra.iloc[i] or np.isnan(sc.iloc[i]):
                            continue
                        rows.append(dict(coin=coin, w=w, L=L, h=h, sc=sc.iloc[i],
                                         ex=fwd.iloc[i] - means[h], yr=pd.Timestamp(df["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    def summ(g):
        n = len(g)
        return pd.Series({"n": n, "mean_ex": g.ex.mean(),
                          "t": g.ex.mean() / (g.ex.std() / np.sqrt(n)) if n > 2 else np.nan})
    d["band"] = pd.cut(d.sc, [-99, 0, 0.5, 1.0, 99], labels=["<0", "0-0.5", "0.5-1", ">1"])
    out["band x L x h"] = d.groupby(["L", "h", "band"]).apply(summ)
    out["spearman sc vs ex by L,h"] = d.groupby(["L", "h"]).apply(lambda g: pd.Series({"n": len(g), "rho": stats.spearmanr(g.sc, g.ex)[0], "p": stats.spearmanr(g.sc, g.ex)[1]}))
    top = d[(d.L == 3) & (d.sc > 0.85)]
    out["L3 sc>0.85 by window, h"] = top.groupby(["h", "w"]).apply(summ)
    out["L3 sc>0.85 by coin, h"] = top.groupby(["h", "coin"]).apply(summ)
    out["L3 sc>0.85 by year, h"] = top.groupby(["h", "yr"]).apply(summ)
    # leave one window out, L3 h5 spearman
    sub = d[(d.L == 3) & (d.h == 5)]
    lo = {}
    for w in sub.w.unique():
        g = sub[sub.w != w]
        lo[w] = stats.spearmanr(g.sc, g.ex)[0]
    out["L3 h5 spearman leaving one window out"] = pd.Series(lo)
    sub3 = d[(d.L == 3) & (d.h == 3)]
    lo3 = {}
    for w in sub3.w.unique():
        g = sub3[sub3.w != w]
        lo3[w] = stats.spearmanr(g.sc, g.ex)[0]
    out["L3 h3 spearman leaving one window out"] = pd.Series(lo3)
    out["cases per window L3 h3"] = sub3.groupby("w").size()
    return out
