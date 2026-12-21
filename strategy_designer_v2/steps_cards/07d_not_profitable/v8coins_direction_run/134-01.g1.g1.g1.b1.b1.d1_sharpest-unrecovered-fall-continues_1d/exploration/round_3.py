import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    drift = {}
    for coin, wins in data["bars"].items():
        v = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            for k in range(0, len(c) - 10, 10):
                v.append(c[k + 10] / c[k] - 1)
        drift[coin] = np.mean(v)
    cases, r10alone, slidealone = [], [], []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            z = r1 / vol20
            fz = z.shift(2)
            slide = (c / c.shift(2) - 1) / vol20.shift(2)
            ret3 = c / c.shift(3) - 1
            r10p = (c / c.shift(10) - 1) / (vol20 * np.sqrt(10))
            inreg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            fwd = c.shift(-10) / c - 1
            wn = int(w[1:])
            for i in range(0, len(b), 10):
                gs = ga = gb = False
                for j in range(i, min(i + 10, len(b))):
                    if not inreg.iloc[j] or np.isnan(fwd.iloc[j]) or np.isnan(r10p.iloc[j]):
                        continue
                    sig = fz.iloc[j] <= -2 and ret3.iloc[j] < 0
                    u = -(fwd.iloc[j] - drift[coin])
                    tot = -fwd.iloc[j]
                    if sig and not gs:
                        gs = True
                        p = np.array([-(c.iloc[j + k] / c.iloc[j] - 1) for k in range(1, 11)])
                        cases.append(dict(coin=coin, w=wn, fz=fz.iloc[j], slide=slide.iloc[j], r10=r10p.iloc[j], unus=u, tot=tot, worstpath=p.min()))
                    if (not sig) and r10p.iloc[j] <= -1 and not ga:
                        ga = True
                        r10alone.append(dict(w=wn, unus=u, r10=r10p.iloc[j]))
                    if (not sig) and slide.iloc[j] <= 0 and fz.iloc[j] > -2 and not gb:
                        gb = True
                        slidealone.append(dict(w=wn, unus=u))
    cs = pd.DataFrame(cases); ra = pd.DataFrame(r10alone); sa = pd.DataFrame(slidealone)
    def summ(x):
        return pd.Series({"n": len(x), "mean": x.mean(), "t": stats.ttest_1samp(x, 0).statistic if len(x) > 2 else np.nan})
    out["signal, slide<=0 (no bounce)"] = summ(cs[cs.slide <= 0].unus)
    out["signal, slide>0 (part bounce)"] = summ(cs[cs.slide > 0].unus)
    out["signal, r10 z<=-1"] = summ(cs[cs.r10 <= -1].unus)
    out["signal, r10 z>-1"] = summ(cs[cs.r10 > -1].unus)
    out["no signal, r10 z<=-1, in regime"] = summ(ra.unus)
    out["no signal, no sharp fall, slide<=0"] = summ(sa.unus)
    out["slope unus on r10 z (signal)"] = pd.Series({"slope": stats.linregress(cs.r10, cs.unus).slope, "t": stats.linregress(cs.r10, cs.unus).slope / stats.linregress(cs.r10, cs.unus).stderr})
    g = np.where(cs.slide <= 0, "no bounce", "part bounce")
    out["worst adverse path and loss by group"] = cs.groupby(g).agg(n=("tot", "size"), mean_tot=("tot", "mean"), worst_tot=("tot", "min"), mean_worstpath=("worstpath", "mean"), min_worstpath=("worstpath", "min"), losers=("tot", lambda x: (x < 0).mean()))
    # crude chained book of case total moves by window, all vs no-bounce
    for name, sub in [("all", cs), ("no bounce", cs[cs.slide <= 0]), ("part bounce", cs[cs.slide > 0])]:
        s = sub.sort_values("w")
        eq = (1 + 0.5 * s.tot).cumprod()
        out["chain of cases (half size) " + name] = pd.Series({"n": len(s), "end": eq.iloc[-1], "maxdd": (eq / eq.cummax() - 1).min()})
    out["signal by window and bounce"] = cs.assign(g=g).groupby(["w", "g"]).agg(n=("unus", "size"), mean=("unus", "mean"))
    return out
