import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    H = [1, 3, 5, 7, 10]
    drift = {}
    for c, ws in bars.items():
        for h in H:
            r = []
            for w, df in ws.items():
                cl = df["close"].values
                idx = np.arange(0, len(cl) - h, h)
                r.extend(cl[idx + h] / cl[idx] - 1)
            drift[(c, h)] = np.mean(r) if r else np.nan
    rows = []
    for c, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            cl = df["close"]; rr = (df["high"] - df["low"]) / df["close"]
            mr = rr.rolling(30, min_periods=30).mean()
            s1 = (cl / cl.shift(1) - 1) / mr
            s3 = (cl / cl.shift(3) - 1) / (mr * np.sqrt(3))
            s5 = (cl / cl.shift(5) - 1) / (mr * np.sqrt(5))
            s10 = (cl / cl.shift(10) - 1) / (mr * np.sqrt(10))
            ra = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "agitated")
            ts = pd.to_datetime(df["timestamp"])
            cl_v = cl.values
            for h in H:
                for i in range(0, len(df) - h, h):
                    if not ra.iloc[i]: continue
                    rows.append(dict(coin=c, win=w, h=h, s1=s1.iloc[i], s3=s3.iloc[i], s5=s5.iloc[i], s10=s10.iloc[i],
                                     day=ts.iloc[i].floor("D"), year=ts.iloc[i].year,
                                     fwd=cl_v[i+h]/cl_v[i]-1 - drift[(c, h)], tot=cl_v[i+h]/cl_v[i]-1))
    d = pd.DataFrame(rows).dropna(subset=["s1"])

    def tclu(g, col="fwd"):
        s = g.groupby("day")[col].sum(); D = len(s)
        if D < 3: return np.nan
        m = g[col].mean(); cnt = g.groupby("day")[col].count()
        se = np.sqrt(D/(D-1) * ((s - cnt*m)**2).sum()) / len(g)
        return m / se if se > 0 else np.nan

    def summ(sub, key):
        out = []
        for k, g in sub.groupby(key, observed=True):
            out.append(dict(key=str(k), n=len(g), days=g.day.nunique(), mean_unusual=g.fwd.mean(), mean_total=g.tot.mean(), t=tclu(g)))
        return pd.DataFrame(out)

    res = {}
    # positive-side terciles of each scaled rise, per horizon
    out = []
    for col in ["s1", "s3", "s5", "s10"]:
        for h in H:
            g = d[(d.h == h) & (d[col] > 0)].dropna(subset=[col])
            if len(g) < 15: continue
            q = pd.qcut(g[col], 3, labels=["low", "mid", "high"])
            for lab in ["low", "mid", "high"]:
                gg = g[q == lab]
                out.append(dict(meas=col, h=h, terc=lab, n=len(gg), lo=gg[col].min(), hi=gg[col].max(),
                                mean_unusual=gg.fwd.mean(), t=tclu(gg)))
            out.append(dict(meas=col, h=h, terc="rho", n=len(g), lo=np.nan, hi=np.nan,
                            mean_unusual=stats.spearmanr(g[col], g.fwd)[0], t=np.nan))
    res["positive side terciles"] = pd.DataFrame(out).round(4).iloc[:40]
    res["positive side terciles cont"] = pd.DataFrame(out).round(4).iloc[40:80]
    mod = d[(d.h == 3) & (d.s1 > 0.5) & (d.s1 <= 1.0)]
    res["s1 0.5-1 h3 by coin"] = summ(mod, "coin")
    res["s1 0.5-1 h3 by year"] = summ(mod, "year")
    big = d[(d.s1 > 1.0)]
    res["s1>1 by horizon"] = summ(big, "h")
    pos = d[(d.s1 > 0.5)]
    res["s1>0.5 by horizon"] = summ(pos, "h")
    s3p = d[(d.h == 5) & (d.s3 > 0.5)]
    res["s3>0.5 h5 by coin"] = summ(s3p, "coin")
    return res
