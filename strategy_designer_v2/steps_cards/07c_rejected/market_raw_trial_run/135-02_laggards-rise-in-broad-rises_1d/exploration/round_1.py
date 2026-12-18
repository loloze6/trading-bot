def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [1, 3, 5, 10, 20]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = pd.DataFrame({k: b[f"other_close_{k}"].astype(float) for k in range(1, 12) if f"other_close_{k}" in b})
            allc = pd.concat([c.rename("self"), oc], axis=1)
            ch = np.sign(allc.diff())
            n = ch.notna().sum(axis=1)
            daily_b = (ch.clip(lower=0).sum(axis=1) - (-ch.clip(upper=0)).sum(axis=1)) / n.replace(0, np.nan)
            breadth = daily_b.rolling(10, min_periods=10).mean()
            lm_self = np.log(c / c.shift(10))
            lm_o = np.log(oc / oc.shift(10))
            def topthird(r):
                v = r.dropna().values
                if len(v) < 2: return np.nan
                k = int(np.ceil(len(v) / 3))
                return np.sort(v)[-k:].mean()
            top = lm_o.apply(topthird, axis=1)
            mean_o = lm_o.mean(axis=1)
            gap = top - lm_self
            for h in H:
                idx = np.arange(0, len(b) - h, h)
                fr = (c.shift(-h) / c - 1).values
                ofr = (oc.shift(-h) / oc - 1).mean(axis=1).values
                for i in idx:
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ts=b["timestamp"].iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     ret=fr[i], rel=fr[i] - ofr[i], breadth=breadth.iloc[i], gap=gap.iloc[i],
                                     gapmean=mean_o.iloc[i] - lm_self.iloc[i], own10=lm_self.iloc[i],
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i]))
    df = pd.DataFrame(rows)
    drift = df.groupby(["coin", "h"])["ret"].mean().rename("drift")
    df = df.join(drift, on=["coin", "h"])
    df["ex"] = df["ret"] - df["drift"]
    df = df.dropna(subset=["gap", "breadth", "ret"])
    out = {}
    def tday(s, d):
        g = s.groupby(d).sum()
        return g.mean() / (g.std(ddof=1) / np.sqrt(len(g))) * 1 if len(g) > 2 else np.nan
    # per horizon: slope of excess and relative return on gap, in and out of breadth>=0.2
    res = []
    for h in H:
        for lab, m in [("in", lambda x: x.breadth >= 0.2), ("out", lambda x: x.breadth < 0.2), ("neg", lambda x: x.breadth <= -0.2)]:
            s = df[(df.h == h) & m(df)]
            if len(s) < 20: continue
            r1 = stats.spearmanr(s.gap, s.ex)
            r2 = stats.spearmanr(s.gap, s.rel)
            q = pd.qcut(s.gap, 3, labels=False, duplicates="drop")
            res.append(dict(h=h, grp=lab, n=len(s), days=s.ts.nunique(), rho_ex=r1[0], p_ex=r1[1], rho_rel=r2[0], p_rel=r2[1],
                            ex_lowgap=s.ex[q == 0].mean(), ex_highgap=s.ex[q == 2].mean(),
                            rel_lowgap=s.rel[q == 0].mean(), rel_highgap=s.rel[q == 2].mean()))
    out["by horizon and breadth"] = pd.DataFrame(res).round(4)
    s = df[df.h == 5].copy()
    s["bq"] = pd.qcut(s.breadth, 5, labels=False, duplicates="drop")
    s["gq"] = pd.qcut(s.gap, 5, labels=False, duplicates="drop")
    out["h5 mean ex: breadth quintile x gap quintile"] = s.pivot_table(index="bq", columns="gq", values="ex", aggfunc="mean").round(4)
    out["h5 mean rel: breadth quintile x gap quintile"] = s.pivot_table(index="bq", columns="gq", values="rel", aggfunc="mean").round(4)
    out["h5 n per breadth quintile"] = s.groupby("bq").agg(n=("ex", "size"), bmin=("breadth", "min"), bmax=("breadth", "max"), ex=("ex", "mean"))
    si = s[s.breadth >= 0.2]
    out["h5 in-regime rho(gap,ex) by trend"] = si.groupby("trend").apply(lambda x: pd.Series(dict(n=len(x), rho=stats.spearmanr(x.gap, x.ex)[0] if len(x) > 10 else np.nan, ex=x.ex.mean()))).round(3)
    out["h5 in-regime rho(gap,ex) by year"] = si.groupby("year").apply(lambda x: pd.Series(dict(n=len(x), rho=stats.spearmanr(x.gap, x.ex)[0] if len(x) > 10 else np.nan, ex=x.ex.mean()))).round(3)
    out["h5 in-regime rho(gap,ex) by coin"] = si.groupby("coin").apply(lambda x: pd.Series(dict(n=len(x), rho=stats.spearmanr(x.gap, x.ex)[0] if len(x) > 10 else np.nan, ex=x.ex.mean()))).round(3)
    # own 10d move vs future in-regime (momentum vs reversal)
    res = []
    for h in H:
        x = df[(df.h == h) & (df.breadth >= 0.2)]
        res.append(dict(h=h, rho_own10_ex=stats.spearmanr(x.own10, x.ex)[0], rho_gapmean_rel=stats.spearmanr(x.gapmean, x.rel)[0], n=len(x)))
    out["in-regime own move vs future"] = pd.DataFrame(res).round(4)
    return out
