def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [5, 10, 20]
    # coin drift / usual move per horizon from non-overlapping grid
    drift = {}; usual = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, df in ws.items():
                cl = df["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
            usual[(c, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    rows = []
    for c, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            cl = df["close"]
            r1 = cl.pct_change()
            sd = r1.rolling(20).std()
            z = r1 / sd
            fallz = z.shift(2)
            slide = cl / cl.shift(2) - 1
            slidez = slide / sd.shift(2)
            trend = df["regime_trend"].values; agit = df["regime_agitation"].values
            day = pd.to_datetime(df["timestamp"]).dt.floor("D")
            n = len(df)
            for i in range(n):
                if np.isnan(fallz.iloc[i]) or np.isnan(slide.iloc[i]):
                    continue
                rec = dict(coin=c, win=w, i=i, day=day.iloc[i], fallz=fallz.iloc[i],
                           slide=slide.iloc[i], slidez=slidez.iloc[i], trend=trend[i], agit=agit[i],
                           year=day.iloc[i].year)
                for h in H:
                    rec["f%d" % h] = cl.iloc[i + h] / cl.iloc[i] - 1 if i + h < n else np.nan
                rows.append(rec)
    A = pd.DataFrame(rows)
    def cases(mask, h):
        d = A[mask & A["f%d" % h].notna()].copy()
        d["cell"] = d["i"] // h
        d = d.sort_values("i").groupby(["coin", "win", "cell"]).head(1)
        d["un"] = -(d["f%d" % h] - d.apply(lambda r: drift[(r.coin, h)], axis=1))
        d["str"] = d["un"] / d.apply(lambda r: usual[(r.coin, h)], axis=1)
        return d
    def ct(d):
        if len(d) < 3: return (len(d), np.nan, np.nan, np.nan)
        m = d["un"].mean(); dev = (d["un"] - m).groupby(d["day"]).sum()
        D = len(dev); se = np.sqrt(D / (D - 1) * (dev ** 2).sum()) / len(d)
        return (len(d), D, m, m / se)
    out = {}
    fc = (A.trend == "falling") & (A.agit == "calm")
    calm = A.agit == "calm"
    sharp = A.fallz <= -2; nos = A.slide < 0
    sets = {"tested FC sharp+slide": fc & sharp & nos,
            "FC sharp+rebound": fc & sharp & ~nos,
            "FC slide no sharp (slidez<=-2)": fc & (A.fallz > -2) & (A.slidez <= -2),
            "calm any trend sharp+slide": calm & sharp & nos,
            "rising/choppy calm sharp+slide": calm & (A.trend != "falling") & sharp & nos,
            "FC all bars": fc}
    tab = []
    for k, m in sets.items():
        for h in H:
            n, D, mu, t = ct(cases(m, h))
            tab.append(dict(set=k, h=h, n=n, days=D, mean_short_unusual=mu, t=t))
    out["sets"] = pd.DataFrame(tab)
    d = cases(sets["tested FC sharp+slide"], 20)
    out["by coin"] = d.groupby("coin")["un"].agg(["count", "mean"])
    out["by year"] = d.groupby("year")["un"].agg(["count", "mean"])
    out["spearman fallz vs un (neg=graded)"] = str(stats.spearmanr(d.fallz, d.un))
    out["spearman slidez vs un (neg=graded)"] = str(stats.spearmanr(d.slidez, d.un))
    d["fq"] = pd.qcut(d.fallz, 3, labels=["sharpest", "mid", "mildest"])
    d["sq"] = pd.qcut(d.slidez, 3, labels=["deepest", "mid", "shallow"])
    out["by fall tercile"] = d.groupby("fq")["un"].agg(["count", "mean"])
    out["by slide tercile"] = d.groupby("sq")["un"].agg(["count", "mean"])
    out["median/trim"] = str(dict(median=d.un.median(), share_pos=(d.un > 0).mean(),
                                 mean_ex_top3=d.un.sort_values().iloc[:-3].mean()))
    return out
