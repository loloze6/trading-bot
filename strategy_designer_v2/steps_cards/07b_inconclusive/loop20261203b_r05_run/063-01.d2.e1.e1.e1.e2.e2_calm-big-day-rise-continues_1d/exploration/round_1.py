import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = [1, 3, 5, 10, 20]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in data["bars"].items():
        # drift per horizon over all windows, non-overlapping grid
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            r = pd.Series(c).pct_change()
            sd = r.rolling(20).std()
            z = (r / sd).values
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            ts = pd.to_datetime(b["timestamp"])
            n = len(c)
            for h in H:
                for start in range(0, n, h):
                    for i in range(start, min(start + h, n)):
                        if rc[i] and np.isfinite(z[i]) and z[i] > 0 and i + h < n:
                            fr = c[i + h] / c[i] - 1
                            rows.append(dict(coin=coin, win=w, h=h, z=z[i], day=ts[i].normalize(),
                                             year=ts[i].year, ex=fr - drift[(coin, h)],
                                             tot=fr, st=(fr - drift[(coin, h)]) / usual[(coin, h)]))
                            break
    df = pd.DataFrame(rows)
    out = {}
    def summ(g):
        dsum = g.groupby("day")["ex"].sum()
        t = dsum.mean() / (dsum.std(ddof=1) / np.sqrt(len(dsum))) if len(dsum) > 1 else np.nan
        sl = stats.linregress(g["z"], g["ex"]) if len(g) > 2 else None
        return pd.Series(dict(n=len(g), days=len(dsum), mean_ex=g["ex"].mean(), t_days=t,
                              mean_tot=g["tot"].mean(), strength=g["st"].mean(),
                              slope=sl.slope if sl else np.nan, slope_t=(sl.slope / sl.stderr) if sl else np.nan))
    out["by_horizon"] = df.groupby("h").apply(summ)
    d10 = df[df.h == 10].copy()
    d10["zq"] = pd.qcut(d10["z"], 4, labels=["q1", "q2", "q3", "q4"])
    out["h10_by_zquartile"] = d10.groupby("zq").apply(summ)
    out["h10_by_coin"] = d10.groupby("coin").apply(summ)
    out["h10_by_year"] = d10.groupby("year").apply(summ)
    d5 = df[df.h == 5].copy()
    d5["zq"] = pd.qcut(d5["z"], 4, labels=["q1", "q2", "q3", "q4"])
    out["h5_by_zquartile"] = d5.groupby("zq").apply(summ)
    d20 = df[df.h == 20].copy()
    d20["zq"] = pd.qcut(d20["z"], 4, labels=["q1", "q2", "q3", "q4"])
    out["h20_by_zquartile"] = d20.groupby("zq").apply(summ)
    out["z_quartile_edges_h10"] = str(np.round(d10["z"].quantile([0.25, 0.5, 0.75]).values, 2))
    return out
