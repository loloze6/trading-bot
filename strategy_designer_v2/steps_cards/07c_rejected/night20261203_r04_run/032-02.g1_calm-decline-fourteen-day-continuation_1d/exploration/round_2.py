def explore(data):
    import numpy as np, pandas as pd
    out = {}
    bars = data["bars"]
    H = [1, 3, 5]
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
            c = pd.Series(b["close"].values)
            n = len(c)
            fc = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")).values
            age = np.zeros(n)
            for i in range(n):
                age[i] = (age[i-1] + 1) if (fc[i] and i > 0) else (1 if fc[i] else 0)
            day = pd.to_datetime(b["timestamp"]).dt.floor("D").astype(str).values
            r1 = c.pct_change(1).values; r3 = c.pct_change(3).values
            r7 = c.pct_change(7).values; r14 = c.pct_change(14).values
            hi20 = (c / c.rolling(20, min_periods=20).max() - 1).values
            ma50 = (c / c.rolling(50, min_periods=50).mean() - 1).values
            vol20 = c.pct_change().rolling(20).std().values
            for h in H:
                for i in range(0, n - h, h):
                    if not fc[i]:
                        continue
                    rows.append(dict(coin=coin, win=w, h=h, day=day[i], ret=c[i+h]/c[i]-1,
                                     r1=r1[i], r3=r3[i], r7=r7[i], r14=r14[i], hi20=hi20[i],
                                     ma50=ma50[i], age=age[i], vol20=vol20[i]))
    df = pd.DataFrame(rows)
    df["ex"] = [r - drift[(c, h)] for r, c, h in zip(df.ret, df.coin, df.h)]

    def clslope(x, v):
        x = x[[v, "ex", "day"]].dropna()
        if len(x) < 20: return (np.nan, np.nan, len(x))
        X = np.column_stack([np.ones(len(x)), x[v].values]); y = x.ex.values
        XtX = np.linalg.inv(X.T @ X); bta = XtX @ X.T @ y; e = y - X @ bta
        meat = np.zeros((2, 2))
        for d, g in pd.DataFrame({"d": x.day.values, "i": range(len(x))}).groupby("d"):
            s = (X[g.i.values] * e[g.i.values, None]).sum(0); meat += np.outer(s, s)
        V = XtX @ meat @ XtX
        return (bta[1], bta[1] / np.sqrt(V[1, 1]), len(x))
    res = []
    for h in H:
        x = df[df.h == h]
        for v in ["r1", "r3", "r7", "r14", "hi20", "ma50", "age", "vol20"]:
            s, t, nn = clslope(x, v)
            res.append(dict(h=h, v=v, slope=s, t=t, n=nn))
    out["clustered slopes of excess on predictor (long-signed)"] = pd.DataFrame(res)
    q = []
    for h in [1, 3]:
        for v in ["r1", "r3", "ma50", "age"]:
            x = df[(df.h == h) & df[v].notna()].copy()
            x["q"] = pd.qcut(x[v].rank(method="first"), 5, labels=False)
            g = x.groupby("q").agg(n=("ex", "size"), val=(v, "mean"), ex=("ex", "mean"), up=("ret", lambda s: (s > 0).mean()))
            g["h"] = h; g["v"] = v
            q.append(g.reset_index())
    out["quintiles"] = pd.concat(q)
    x3 = df[df.h == 3].copy()
    x3["yr"] = x3.day.str[:4]
    out["h3 r3 quintile by year (q0 lowest)"] = x3.assign(q=pd.qcut(x3.r3.rank(method="first"), 3, labels=False)).groupby(["yr", "q"]).ex.agg(["size", "mean"])
    return out
