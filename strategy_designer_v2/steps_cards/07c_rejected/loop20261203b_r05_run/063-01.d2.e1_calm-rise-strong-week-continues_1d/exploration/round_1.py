import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        for h in H:
            allr = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                allr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = (np.mean(allr), np.std(allr, ddof=1))
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            s30 = r1.rolling(30).std()
            sc5 = (c / c.shift(5) - 1) / (s30 * np.sqrt(5))
            sc1 = r1 / s30
            reg = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    if not reg.iloc[i] or np.isnan(sc5.iloc[i]):
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    m, s = drift[(coin, h)]
                    rows.append(dict(coin=coin, w=w, h=h, sc5=sc5.iloc[i], sc1=sc1.iloc[i],
                                     ex=fr - m, z=(fr - m) / s, tot=fr,
                                     year=day.iloc[i].year, day=day.iloc[i]))
    d = pd.DataFrame(rows)
    out = {}

    def tday(g):
        s = g.groupby("day")["ex"].sum()
        n = len(g)
        if len(s) < 3:
            return np.nan
        return g["ex"].mean() / (s.std(ddof=1) * np.sqrt(len(s)) / n)

    # by horizon and quintile of sc5
    res = []
    for h in H:
        g = d[d.h == h].copy()
        g["q"] = pd.qcut(g["sc5"], 5, labels=False)
        for q, gg in g.groupby("q"):
            res.append(dict(h=h, q=q, n=len(gg), sc5=gg.sc5.mean(), ex=gg.ex.mean(),
                            tot=gg.tot.mean(), t=tday(gg)))
        res.append(dict(h=h, q="all", n=len(g), sc5=g.sc5.mean(), ex=g.ex.mean(),
                        tot=g.tot.mean(), t=tday(g)))
        res.append(dict(h=h, q="corr", n=len(g), sc5=np.nan,
                        ex=stats.spearmanr(g.sc5, g.ex)[0], tot=np.nan, t=np.nan))
    out["sc5_quintiles_by_h"] = pd.DataFrame(res)

    res = []
    for h in H:
        g = d[d.h == h].copy()
        g["q"] = pd.qcut(g["sc1"], 5, labels=False)
        for q, gg in g.groupby("q"):
            res.append(dict(h=h, q=q, n=len(gg), sc1=gg.sc1.mean(), ex=gg.ex.mean(), t=tday(gg)))
    out["sc1_quintiles_by_h"] = pd.DataFrame(res)

    # long side: sc5>0 graded, by coin and year at h=10 and h=5
    res = []
    for h in [5, 10]:
        g = d[(d.h == h)]
        for key, gg in list(g.groupby("coin")) + list(g.groupby("year")):
            pos = gg[gg.sc5 > 0]
            neg = gg[gg.sc5 <= 0]
            res.append(dict(h=h, key=key, n=len(gg), ex_all=gg.ex.mean(),
                            ex_up=pos.ex.mean(), ex_down=neg.ex.mean(),
                            corr=stats.spearmanr(gg.sc5, gg.ex)[0] if len(gg) > 5 else np.nan))
    out["by_coin_year"] = pd.DataFrame(res)
    return out
