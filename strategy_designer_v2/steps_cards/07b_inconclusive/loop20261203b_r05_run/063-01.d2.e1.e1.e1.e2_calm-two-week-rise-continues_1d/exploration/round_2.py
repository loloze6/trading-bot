import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    h = 5
    recs = []
    for coin, wins in bars.items():
        r = []
        for w, df in wins.items():
            c = df["close"].values
            idx = np.arange(0, len(c) - h, h)
            r.extend(c[idx + h] / c[idx] - 1)
        drift = np.mean(r)
        sd = np.std(r, ddof=1)
        for w, df in wins.items():
            c = df["close"].values
            f = df["forecast"].fillna(0).values
            rt = df["regime_trend"].values; ra = df["regime_agitation"].values
            day = pd.to_datetime(df["timestamp"]).dt.floor("D").astype("int64").values
            for i in np.arange(0, len(c) - h, h):
                if rt[i] == "rising" and ra[i] == "calm" and f[i] > 0:
                    ex = c[i + h] / c[i] - 1 - drift
                    recs.append(dict(coin=coin, win=w, day=day[i], f=f[i], ex=ex, z=ex / sd))
    d = pd.DataFrame(recs)

    def slope_t(sub, y="ex"):
        X = sub["f"].values; Y = sub[y].values
        if len(sub) < 10: return np.nan, np.nan
        xm = X - X.mean(); b = (xm * (Y - Y.mean())).sum() / (xm ** 2).sum()
        res = Y - Y.mean() - b * xm
        g = pd.Series(xm * res).groupby(sub["day"].values).sum(); G = len(g)
        se = np.sqrt((g ** 2).sum() * G / (G - 1)) / (xm ** 2).sum()
        return b, b / se

    out = {}
    sp = stats.spearmanr(d.f, d.ex)
    out["spearman_rho"] = float(sp.correlation); out["spearman_p"] = float(sp.pvalue)
    q = d.ex.quantile([0.05, 0.95]).values
    dw = d.assign(ex=d.ex.clip(q[0], q[1]))
    out["winsor_slope_t"] = pd.Series(slope_t(dw), index=["slope", "t"])
    out["zscaled_slope_t"] = pd.Series(slope_t(d, "z"), index=["slope", "t"])
    loo = {}
    for w in sorted(d.win.unique(), key=lambda s: int(s[1:])):
        loo[w] = slope_t(d[d.win != w])[1]
    out["loo_window_t"] = pd.Series(loo)
    out["cases_per_window"] = d.groupby("win").size()
    d["q"] = pd.qcut(d.f, 4, labels=["q1", "q2", "q3", "q4"])
    out["quartiles"] = d.groupby("q")[["f", "ex", "z"]].mean().assign(n=d.groupby("q").size(),
        share_pos=d.groupby("q")["ex"].apply(lambda s: (s > 0).mean()))
    out["no_btc_slope_t"] = pd.Series(slope_t(d[d.coin != "BTCUSD"]), index=["slope", "t"])
    return out
