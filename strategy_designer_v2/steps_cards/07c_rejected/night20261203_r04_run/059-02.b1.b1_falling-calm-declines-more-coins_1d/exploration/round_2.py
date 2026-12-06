import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [3, 5]
    rows = []
    coin_mean = {}
    for coin, wins in data["bars"].items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            coin_mean[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r1 = c.pct_change()
            hi = c.rolling(14, min_periods=14).max()
            sd = r1.rolling(30, min_periods=30).std()
            depth = (c - hi) / hi / sd
            r3 = (c / c.shift(3) - 1) / (sd * np.sqrt(3))
            r5 = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
            r7 = (c / c.shift(7) - 1) / (sd * np.sqrt(7))
            fc = df["forecast"]
            reg = (df["regime_trend"] == "falling") & (df["regime_agitation"] == "calm")
            for h in H:
                for i in np.arange(0, len(c) - h, h):
                    if not reg.iloc[i]:
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, depth=depth.iloc[i], fc=fc.iloc[i],
                                     r3=r3.iloc[i], r5=r5.iloc[i], r7=r7.iloc[i], fr=fr,
                                     ex=fr - coin_mean[(coin, h)], day=str(df["timestamp"].iloc[i])[:10]))
    d = pd.DataFrame(rows).dropna(subset=["depth", "fr", "r3"])
    out = {}
    def tday(x, col):
        s = x.groupby("day")[col].sum()
        dev = x.groupby("day")[col].sum()
        return s.mean() / (s.std() / np.sqrt(len(s))), len(s)
    res = []
    for h in H:
        x = d[d.h == h].copy()
        for var in ["depth", "fc", "r3", "r5", "r7"]:
            xx = x.dropna(subset=[var]).copy()
            q = pd.qcut(xx[var].rank(method="first"), 3, labels=False)
            for k in range(3):
                g = xx[q == k]
                t, nd = tday(g, "ex")
                res.append(dict(h=h, var=var, tercile=k, n=len(g), mean_ex=round(g.ex.mean(), 4),
                                t_day=round(t, 2), days=nd))
    out["excess by tercile (0 most negative) per variable"] = pd.DataFrame(res)
    # graded short score: -(scaled r3) weighted short gain, day-clustered t
    g2 = []
    for h in H:
        x = d[d.h == h].copy()
        for var in ["depth", "r3", "r5"]:
            xx = x.dropna(subset=[var]).copy()
            w = (-xx[var]).clip(lower=0)
            xx["g"] = w * (-xx["ex"])
            t, nd = tday(xx, "g")
            g2.append(dict(h=h, var=var, mean=round(xx.g.mean(), 5), t_day=round(t, 2), days=nd,
                           share_neg=round((xx[var] < 0).mean(), 2)))
    out["graded short gain weight=max(-var,0)"] = pd.DataFrame(g2)
    x = d[d.h == 3]
    out["h3 r3 rho by coin"] = x.groupby("coin").apply(lambda s: pd.Series(dict(n=len(s),
        rho=stats.spearmanr(s.r3, s.ex)[0] if len(s) > 5 else np.nan, mean_ex=s.ex.mean()))).round(3)
    out["h3 r3 rho by window"] = x.groupby("w").apply(lambda s: pd.Series(dict(n=len(s),
        rho=stats.spearmanr(s.r3, s.ex)[0] if len(s) > 5 else np.nan, mean_ex=s.ex.mean()))).round(3)
    out["corr depth vs fc"] = round(d[d.h == 5][["depth", "fc"]].dropna().corr(method="spearman").iloc[0, 1], 3)
    return out
