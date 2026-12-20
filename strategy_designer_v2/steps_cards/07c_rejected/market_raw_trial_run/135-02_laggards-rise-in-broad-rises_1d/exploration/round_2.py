def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [5, 10, 20]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = pd.DataFrame({k: b[f"other_close_{k}"].astype(float) for k in range(1, 12) if f"other_close_{k}" in b})
            allc = pd.concat([c.rename("self"), oc], axis=1)
            ch = np.sign(allc.diff())
            n = ch.notna().sum(axis=1)
            daily_b = (ch.clip(lower=0).sum(axis=1) + ch.clip(upper=0).sum(axis=1)) / n.replace(0, np.nan)
            breadth = daily_b.rolling(10, min_periods=10).mean()
            lm_self = np.log(c / c.shift(10))
            lm_o = np.log(oc / oc.shift(10))
            def topthird(r):
                v = r.dropna().values
                if len(v) < 2: return np.nan
                k = int(np.ceil(len(v) / 3))
                return np.sort(v)[-k:].mean()
            top = lm_o.apply(topthird, axis=1)
            rank = lm_o.lt(lm_self, axis=0).sum(axis=1) / lm_o.notna().sum(axis=1).replace(0, np.nan)
            for h in H:
                fr = (c.shift(-h) / c - 1).values
                ofr = (oc.shift(-h) / oc - 1).mean(axis=1).values
                for i in np.arange(0, len(b) - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, ts=b["timestamp"].iloc[i],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year,
                                     ret=fr[i], rel=fr[i] - ofr[i], breadth=breadth.iloc[i],
                                     gap=top.iloc[i] - lm_self.iloc[i], own10=lm_self.iloc[i], rank=rank.iloc[i],
                                     wn=int(str(w)[1:])))
    df = pd.DataFrame(rows)
    df = df.join(df.groupby(["coin", "h"])["ret"].mean().rename("drift"), on=["coin", "h"])
    df["ex"] = df["ret"] - df["drift"]
    df = df.dropna(subset=["gap", "breadth", "ret", "rank"])
    out = {}
    def slope_t(s, xcol, ycol):
        # standardise x within group, per-case contribution x*y, sum per day, t of mean
        x = (s[xcol] - s[xcol].mean()) / s[xcol].std()
        g = (x * (s[ycol] - s[ycol].mean())).groupby(s.ts).sum()
        return g.mean() / (g.std(ddof=1) / np.sqrt(len(g))), len(g)
    res = []
    for h in H:
        for lab, m in [("in>=0.2", df.breadth >= 0.2), ("0..0.2", (df.breadth >= 0) & (df.breadth < 0.2)),
                       ("<0", df.breadth < 0), ("all", df.breadth > -9)]:
            s = df[(df.h == h) & m]
            for xc in ["own10", "rank"]:
                for yc in ["ex", "rel"]:
                    t, nd = slope_t(s, xc, yc)
                    res.append(dict(h=h, grp=lab, x=xc, y=yc, n=len(s), days=nd,
                                    rho=stats.spearmanr(s[xc], s[yc])[0], t_day=t))
    out["momentum: own move/rank vs future, by breadth"] = pd.DataFrame(res).round(3)
    # top third vs bottom third by rank, in broad rises, mean rel and ex
    res = []
    for h in H:
        s = df[(df.h == h) & (df.breadth >= 0.2)]
        for lab, m in [("leaders rank>=2/3", s["rank"] >= 2/3), ("middle", (s["rank"] > 1/3) & (s["rank"] < 2/3)), ("laggards rank<=1/3", s["rank"] <= 1/3)]:
            x = s[m]
            g = x.groupby("ts")["rel"].mean()
            res.append(dict(h=h, grp=lab, n=len(x), days=len(g), rel=x.rel.mean(), ex=x.ex.mean(), ret=x.ret.mean(),
                            t_rel=g.mean() / (g.std(ddof=1) / np.sqrt(len(g)))))
    out["broad rises: leaders vs laggards"] = pd.DataFrame(res).round(4)
    # stability of h10 rank->rel in broad rises: by year and by window half
    s = df[(df.h == 10) & (df.breadth >= 0.2)]
    out["h10 broad: rho(rank,rel) by year"] = s.groupby("year").apply(lambda x: pd.Series(dict(n=len(x), rho=stats.spearmanr(x["rank"], x.rel)[0] if len(x) > 8 else np.nan))).round(3)
    s5 = df[(df.h == 5) & (df.breadth >= 0.2)]
    out["h5 broad: rho(rank,rel) by year"] = s5.groupby("year").apply(lambda x: pd.Series(dict(n=len(x), rho=stats.spearmanr(x["rank"], x.rel)[0] if len(x) > 8 else np.nan))).round(3)
    # graded with breadth: rank x breadth interaction on rel, h10
    res = []
    for h in H:
        s = df[df.h == h].copy()
        s["bq"] = pd.qcut(s.breadth, 4, labels=False, duplicates="drop")
        for q, x in s.groupby("bq"):
            res.append(dict(h=h, bq=q, bmin=x.breadth.min(), n=len(x), rho_rank_rel=stats.spearmanr(x["rank"], x.rel)[0],
                            rho_gap_ex=stats.spearmanr(x.gap, x.ex)[0]))
    out["by breadth quartile"] = pd.DataFrame(res).round(3)
    return out
