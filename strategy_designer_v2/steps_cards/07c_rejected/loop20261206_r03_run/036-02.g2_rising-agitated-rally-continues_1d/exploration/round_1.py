import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    H = [1, 3, 5, 7, 10]
    drift = {}
    # coin normal drift per horizon: non-overlapping grid over all windows
    for c, ws in bars.items():
        for h in H:
            r = []
            for w, df in ws.items():
                cl = df["close"].values
                idx = np.arange(0, len(cl) - h, h)
                r.extend(cl[idx + h] / cl[idx] - 1)
            drift[(c, h)] = np.mean(r) if r else np.nan
    for c, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            cl = df["close"]; rr = (df["high"] - df["low"]) / df["close"]
            mr = rr.rolling(30, min_periods=30).mean()
            s1 = (cl / cl.shift(1) - 1) / mr
            s3 = (cl / cl.shift(3) - 1) / (mr * np.sqrt(3))
            s5 = (cl / cl.shift(5) - 1) / (mr * np.sqrt(5))
            ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            year = pd.to_datetime(df["timestamp"]).dt.year
            for h in H:
                cl_v = cl.values
                for i in range(0, len(df) - h, h):
                    rows.append(dict(coin=c, win=w, h=h, ra=bool(ra.iloc[i]), s1=s1.iloc[i], s3=s3.iloc[i], s5=s5.iloc[i],
                                     day=day.iloc[i], year=year.iloc[i], fwd=cl_v[i+h]/cl_v[i]-1 - drift[(c, h)],
                                     tot=cl_v[i+h]/cl_v[i]-1))
    d = pd.DataFrame(rows).dropna(subset=["s1"])

    def tclu(g, col="fwd"):
        s = g.groupby("day")[col].sum(); D = len(s)
        if D < 3: return np.nan
        m = g[col].mean(); se = np.sqrt(D/(D-1) * ((s - g.groupby("day")[col].count()*m)**2).sum()) / len(g)
        return m / se if se > 0 else np.nan

    def summ(sub, key):
        out = []
        for k, g in sub.groupby(key, observed=True):
            out.append(dict(key=str(k), n=len(g), mean_unusual=g["fwd"].mean(), mean_total=g["tot"].mean(), t=tclu(g)))
        return pd.DataFrame(out)

    res = {}
    bins = [-np.inf, -1, -0.5, 0, 0.5, 1, 1.5, np.inf]
    ra = d[d.ra].copy()
    for col in ["s1", "s3", "s5"]:
        ra[col + "b"] = pd.cut(ra[col], bins)
    for h in [1, 3, 5, 7, 10]:
        res[f"RA s1 bucket h{h}"] = summ(ra[ra.h == h], "s1b")
    for h in [3, 7]:
        res[f"RA s3 bucket h{h}"] = summ(ra[ra.h == h], "s3b")
        res[f"RA s5 bucket h{h}"] = summ(ra[ra.h == h], "s5b")
    # all regimes s1>=1
    allr = d.copy(); allr["s1b"] = pd.cut(allr.s1, bins)
    res["ALL regimes s1 bucket h3"] = summ(allr[allr.h == 3], "s1b")
    sig = ra[(ra.h == 3) & (ra.s1 >= 1)]
    res["RA s1>=1 h3 by coin"] = summ(sig, "coin")
    res["RA s1>=1 h3 by year"] = summ(sig, "year")
    # rank correlation in RA
    for h in [1, 3, 5, 7, 10]:
        g = ra[ra.h == h]
        for col in ["s1", "s3", "s5"]:
            gg = g.dropna(subset=[col])
            res[f"spearman RA {col} h{h}"] = f"rho {stats.spearmanr(gg[col], gg.fwd)[0]:.3f} n {len(gg)}"
    return res
