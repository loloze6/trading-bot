import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    hs = [1, 3, 5, 10, 20]
    recs = []
    for coin, wins in bars.items():
        # coin drift per horizon over all windows
        drift = {}
        for h in hs:
            r = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                r.extend(c[idx + h] / c[idx] - 1)
            drift[h] = np.mean(r) if r else np.nan
        usual5 = None
        for w, df in wins.items():
            c = df["close"].values
            f = df["forecast"].fillna(0).values
            raw = df.get("debug_info.components.scaled_rise_10d.last_history_value")
            raw = raw.values if raw is not None else np.full(len(c), np.nan)
            rt = df["regime_trend"].values; ra = df["regime_agitation"].values
            day = pd.to_datetime(df["timestamp"]).dt.floor("D").astype("int64").values
            year = pd.to_datetime(df["timestamp"]).dt.year.values
            for h in hs:
                idx = np.arange(0, len(c) - h, h)
                for i in idx:
                    recs.append(dict(coin=coin, win=w, h=h, year=year[i], day=day[i],
                                     rc=(rt[i] == "rising") and (ra[i] == "calm"),
                                     trend=rt[i], ag=ra[i], f=f[i], raw=raw[i],
                                     ex=c[i + h] / c[i] - 1 - drift[h], tot=c[i + h] / c[i] - 1))
    d = pd.DataFrame(recs)

    def clust_slope(sub, x="f"):
        sub = sub.dropna(subset=[x, "ex"])
        if len(sub) < 10: return pd.Series(dict(n=len(sub)))
        X = sub[x].values; y = sub["ex"].values
        xm = X - X.mean(); b = (xm * (y - y.mean())).sum() / (xm ** 2).sum()
        res = y - y.mean() - b * xm
        g = pd.Series(xm * res).groupby(sub["day"].values).sum()
        G = len(g); se = np.sqrt((g ** 2).sum() * G / (G - 1)) / (xm ** 2).sum()
        dm = pd.Series(y).groupby(sub["day"].values).sum()
        return pd.Series(dict(n=len(sub), days=G, slope=b, t=b / se, mean_ex=y.mean(),
                              t_mean=y.mean() / (y.std(ddof=1) / np.sqrt(len(y)))))

    out = {}
    rc = d[d.rc]
    out["by_h_fpos"] = rc[rc.f > 0].groupby("h").apply(clust_slope)
    out["by_h_all_rc_slope_on_raw"] = rc.groupby("h").apply(lambda s: clust_slope(s, "raw"))
    s5 = rc[(rc.h == 5)]
    out["h5_f0_vs_fpos"] = s5.assign(pos=s5.f > 0).groupby("pos")["ex"].agg(["count", "mean", "std"])
    p5 = s5[s5.f > 0].copy()
    p5["terc"] = pd.qcut(p5.f, 3, labels=["low", "mid", "top"])
    out["h5_terciles"] = p5.groupby("terc")["ex"].agg(["count", "mean", "median"])
    out["h5_by_coin"] = p5.groupby("coin").apply(clust_slope)
    out["h5_by_year"] = p5.groupby("year").apply(clust_slope)
    p10 = rc[(rc.h == 10) & (rc.f > 0)].copy()
    p10["terc"] = pd.qcut(p10.f, 3, labels=["low", "mid", "top"])
    out["h10_terciles"] = p10.groupby("terc")["ex"].agg(["count", "mean", "median"])
    # outside regime for comparison: forecast not recorded, use raw where present
    out["h5_by_regime_raw_pos"] = d[(d.h == 5) & (d.raw > 0)].groupby(["trend", "ag"]).apply(lambda s: clust_slope(s, "raw"))
    return out
