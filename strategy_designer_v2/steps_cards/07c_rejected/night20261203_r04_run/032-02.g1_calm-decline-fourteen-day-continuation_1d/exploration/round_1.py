def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    H = [1, 3, 5, 10]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            fc = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").astype(str).values
            r7 = pd.Series(c).pct_change(7).values
            r14 = pd.Series(c).pct_change(14).values
            r30 = pd.Series(c).pct_change(30).values
            for h in H:
                for i in range(0, n - h, h):
                    if not fc.iloc[i]:
                        continue
                    rows.append(dict(coin=coin, win=w, h=h, day=day[i], i=i,
                                     ret=c[i + h] / c[i] - 1, r7=r7[i], r14=r14[i], r30=r30[i],
                                     yr=day[i][:4]))
    df = pd.DataFrame(rows)
    df["ex"] = df.apply(lambda r: r["ret"] - drift[(r["coin"], r["h"])], axis=1)
    out["cases per h"] = df.groupby("h").size()

    def tday(x):
        g = x.groupby("day")["ex"].sum()
        n = len(x)
        m = x["ex"].mean()
        se = np.sqrt((g ** 2).sum() - 0) / n if n > 1 else np.nan
        return m / se if se and se > 0 else np.nan

    # overall excess by horizon
    res = []
    for h in H:
        x = df[df.h == h]
        res.append(dict(h=h, n=len(x), mean_ret=x.ret.mean(), mean_ex=x.ex.mean(), t_ex=tday(x),
                        slope14=stats.linregress(-x.r14.fillna(0), x.ex).slope if x.r14.notna().sum() > 5 else np.nan,
                        corr14=x[["r14", "ex"]].corr().iloc[0, 1],
                        corr7=x[["r7", "ex"]].corr().iloc[0, 1],
                        corr30=x[["r30", "ex"]].corr().iloc[0, 1]))
    out["by horizon (excess, long-signed)"] = pd.DataFrame(res)
    # quintiles of r14 by horizon
    q = []
    for h in H:
        x = df[(df.h == h) & df.r14.notna()].copy()
        x["q"] = pd.qcut(x.r14, 5, labels=False)
        g = x.groupby("q").agg(n=("ex", "size"), r14=("r14", "mean"), ex=("ex", "mean"), up=("ret", lambda s: (s > 0).mean()))
        g["h"] = h
        q.append(g.reset_index())
    out["r14 quintiles (0=deepest fall)"] = pd.concat(q)
    x3 = df[df.h == 3].copy()
    out["h3 by coin"] = x3.groupby("coin").agg(n=("ex", "size"), ex=("ex", "mean"), corr14=("r14", lambda s: s.corr(x3.loc[s.index, "ex"])))
    out["h3 by year"] = x3.groupby("yr").agg(n=("ex", "size"), ex=("ex", "mean"), corr14=("r14", lambda s: s.corr(x3.loc[s.index, "ex"])))
    out["h3 by window"] = x3.groupby("win").agg(n=("ex", "size"), ex=("ex", "mean"))
    # 7 and 30 quintiles at h=3 and h=10
    q2 = []
    for h in [3, 10]:
        for v in ["r7", "r30"]:
            x = df[(df.h == h) & df[v].notna()].copy()
            x["q"] = pd.qcut(x[v], 5, labels=False)
            g = x.groupby("q").agg(n=("ex", "size"), val=(v, "mean"), ex=("ex", "mean"))
            g["h"] = h; g["v"] = v
            q2.append(g.reset_index())
    out["r7/r30 quintiles"] = pd.concat(q2)
    return out
