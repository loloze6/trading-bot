import pandas as pd, numpy as np
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    hs = [1, 3, 5, 10]
    coin_mean = {}
    for coin, wins in bars.items():
        for h in hs:
            rets = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rets += list(c[idx + h] / c[idx] - 1)
            coin_mean[(coin, h)] = np.mean(rets) if rets else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            sd = r1.rolling(30).std()
            r3 = c / c.shift(3) - 1
            sc = r3 / (sd * np.sqrt(3))
            ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            for h in hs:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(df) - h, h)
                for i in idx:
                    if np.isnan(sc.iloc[i]):
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, ra=bool(ra.iloc[i]), sc=sc.iloc[i],
                                     r3=r3.iloc[i], fc=df["forecast"].iloc[i],
                                     ex=fwd.iloc[i] - coin_mean[(coin, h)], tot=fwd.iloc[i],
                                     day=df["timestamp"].iloc[i], yr=pd.Timestamp(df["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows)
    out = {}
    ra = d[d.ra]
    def summ(g):
        return pd.Series({"n": len(g), "mean_ex": g.ex.mean(), "t": g.ex.mean() / (g.ex.std() / np.sqrt(len(g))) if len(g) > 2 else np.nan,
                          "mean_tot": g.tot.mean()})
    ra = ra.copy()
    ra["q"] = ra.groupby("h")["sc"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["RA by h x quintile of scaled 3d ret"] = ra.groupby(["h", "q"]).apply(summ)
    out["RA sc range per quintile (h=3)"] = ra[ra.h == 3].groupby("q")["sc"].agg(["min", "max"])
    out["RA all by h"] = ra.groupby("h").apply(summ)
    out["corr sc vs ex RA by h"] = ra.groupby("h").apply(lambda g: pd.Series({"spearman": stats.spearmanr(g.sc, g.ex)[0], "p": stats.spearmanr(g.sc, g.ex)[1]}))
    nr = d[~d.ra].copy()
    out["non-RA corr sc vs ex by h"] = nr.groupby("h").apply(lambda g: pd.Series({"n": len(g), "spearman": stats.spearmanr(g.sc, g.ex)[0]}))
    r3 = ra[ra.h == 3]
    out["RA h3 sc>0 by coin"] = r3[r3.sc > 0].groupby("coin").apply(summ)
    out["RA h3 sc>0 by window"] = r3[r3.sc > 0].groupby("w").apply(summ)
    out["RA h3 sc<0 by coin"] = r3[r3.sc < 0].groupby("coin").apply(summ)
    r5 = ra[ra.h == 5]
    out["RA h5 sc sign"] = r5.groupby(r5.sc > 0).apply(summ)
    r10 = ra[ra.h == 10]
    out["RA h10 sc sign"] = r10.groupby(r10.sc > 0).apply(summ)
    return out
