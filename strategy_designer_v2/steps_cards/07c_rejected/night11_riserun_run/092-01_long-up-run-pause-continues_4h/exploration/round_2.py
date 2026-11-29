def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [6, 18, 36]
    rows = []
    stats = {}
    for coin, wins in bars.items():
        for h in H:
            rs = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(list(c[idx + h] / c[idx] - 1))
            rs = np.array(rs)
            stats[(coin, h)] = (np.nanmean(rs), np.nanstd(rs, ddof=1))
        for w, df in wins.items():
            c = df["close"].values.astype(float)
            ts = pd.to_datetime(df["timestamp"]).values
            n = len(c)
            r1 = np.full(n, np.nan); r1[1:] = c[1:] / c[:-1] - 1
            up = np.zeros(n, bool); up[1:] = c[1:] > c[:-1]
            run = np.zeros(n, int)
            for i in range(1, n):
                run[i] = run[i - 1] + 1 if up[i] else 0
            tr60 = np.full(n, np.nan)
            tr60[360:] = c[360:] / c[:-360] - 1
            s = pd.Series(r1)
            v30 = s.rolling(180).std()
            vmed = v30.rolling(2190, min_periods=1000).median()
            ag = (v30 > vmed).astype(float).values
            ag[np.isnan(vmed.values)] = np.nan
            for i in range(2, n):
                if c[i] < c[i - 1] and run[i - 1] >= 1:
                    k = run[i - 1]
                    rec = dict(coin=coin, w=w, i=i, k=k, tr=tr60[i], ag=ag[i],
                               day=pd.Timestamp(ts[i]).floor("D"))
                    for h in H:
                        if i + h < n:
                            m, sd = stats[(coin, h)]
                            rec[f"u{h}"] = c[i + h] / c[i] - 1 - m
                            rec[f"cell{h}"] = i // h
                    rows.append(rec)
    D = pd.DataFrame(rows)

    def ct(x, day):
        g = pd.DataFrame({"x": x, "d": day}).dropna()
        N = len(g)
        if N < 5: return (np.nan, np.nan, N)
        m = g.x.mean()
        s = g.groupby("d").x.agg(["sum", "count"])
        Dn = len(s)
        se = np.sqrt(Dn / (Dn - 1) * ((s["sum"] - s["count"] * m) ** 2).sum()) / N
        return (m, m / se, N)

    out = {}
    res = []
    for h in [18, 36]:
        d = D.dropna(subset=[f"u{h}"]).sort_values("i").groupby(["coin", "w", f"cell{h}"]).head(1).copy()
        d["kb"] = pd.cut(d.k, [0, 2, 3, 30], labels=["1-2", "3", "4+"])
        d["trb"] = pd.cut(d.tr, [-10, -0.1, 0.1, 100], labels=["falling", "choppy", "rising"])
        for (tb, kb), g in d.groupby(["trb", "kb"], observed=True):
            m, t, N = ct(g[f"u{h}"], g.day)
            res.append(dict(h=h, trend=tb, k=kb, mean=m, t=t, n=N))
        for (a, kb), g in d.dropna(subset=["ag"]).groupby(["ag", "kb"], observed=True):
            m, t, N = ct(g[f"u{h}"], g.day)
            res.append(dict(h=h, trend="agit" if a == 1 else "calm", k=kb, mean=m, t=t, n=N))
    out["trend_x_k"] = pd.DataFrame(res).round(5)
    # slope of u18 on k within rising, falling
    d = D.dropna(subset=["u18"]).sort_values("i").groupby(["coin", "w", "cell18"]).head(1).copy()
    d["trb"] = pd.cut(d.tr, [-10, -0.1, 0.1, 100], labels=["falling", "choppy", "rising"])
    sl = []
    for tb, g in d.groupby("trb", observed=True):
        x = np.minimum(g.k, 10); y = g.u18
        r = np.corrcoef(x, y)[0, 1]
        sl.append(dict(trend=tb, corr=r, t=r * np.sqrt((len(g) - 2) / (1 - r * r)), n=len(g)))
    out["k_corr_by_trend"] = pd.DataFrame(sl).round(4)
    # long runs by coin, all trends, 18
    d["long"] = d.k >= 4
    out["k4plus_by_coin"] = pd.DataFrame([dict(coin=c, **dict(zip(["mean", "t", "n"], ct(g.u18, g.day)))) for c, g in d[d.long].groupby("coin")]).round(5)
    out["k4plus_by_window"] = pd.DataFrame([dict(w=c, **dict(zip(["mean", "t", "n"], ct(g.u18, g.day)))) for c, g in d[d.long].groupby("w")]).round(5)
    return out
