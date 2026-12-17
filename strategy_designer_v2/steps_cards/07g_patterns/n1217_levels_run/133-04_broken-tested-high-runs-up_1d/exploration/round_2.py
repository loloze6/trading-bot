def explore(data):
    import numpy as np, pandas as pd
    H = 5
    def tstat(s):
        s = pd.Series(s).dropna()
        return s.mean() / (s.std() / np.sqrt(len(s))) if len(s) > 2 and s.std() > 0 else np.nan
    def summ(df, by, col="ex"):
        a = df.groupby(by)[col].agg(["count", "mean"])
        a["t"] = df.groupby(by)[col].apply(tstat)
        return a.round(4)
    rows, ev = [], []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            if n < 30:
                continue
            c = b["close"].astype(float).values
            hi = b["high"].astype(float).values
            lo = b["low"].astype(float).values
            fc = b["forecast"].fillna(0).astype(float).values
            dfc = np.r_[0, np.diff(fc)]
            r1 = pd.Series(c).pct_change().values
            vol20 = pd.Series(r1).rolling(20, min_periods=15).std().values
            trend = b["regime_trend"].astype(str).values
            agit = b["regime_agitation"].astype(str).values
            sh = np.array([i >= 2 and i + 2 < n and hi[i] == hi[i-2:i+3].max() for i in range(n)])
            sl = np.array([i >= 2 and i + 2 < n and lo[i] == lo[i-2:i+3].min() for i in range(n)])
            for t in range(0, n - H, H):
                rows.append(dict(coin=coin, w=w, fwd=c[t+H]/c[t]-1,
                                 past5=c[t]/c[t-5]-1 if t >= 5 else np.nan,
                                 vol=vol20[t], reg=trend[t]+"_"+agit[t],
                                 sig=int(dfc[t] >= 2),
                                 wd=pd.Timestamp(b["timestamp"].iloc[t]).weekday()))
            # level-break events, first per grid cell
            used = set()
            for t in range(30, n - H):
                cell = t // H
                lo_i = max(0, t - 90)
                idx_h = [i for i in range(lo_i, t - 2) if sh[i]]
                idx_l = [i for i in range(lo_i, t - 2) if sl[i]]
                # break down through a tested low (close crossed below a swing-low level)
                lv = [lo[i] for i in idx_l if c[t] < lo[i] <= c[t-1]]
                if lv:
                    L = max(lv)
                    k = sum(abs(lo[i]/L - 1) <= .02 for i in idx_l)
                    if ("d", cell) not in used:
                        used.add(("d", cell))
                        ev.append(dict(coin=coin, kind="down", k=k, fwd=c[t+H]/c[t]-1,
                                       marg=1 - c[t]/L, reg=trend[t]+"_"+agit[t]))
                hv = [hi[i] for i in idx_h if c[t] > hi[i] >= c[t-1]]
                if hv:
                    Hh = min(hv)
                    k = sum(abs(hi[i]/Hh - 1) <= .02 for i in idx_h)
                    if ("u", cell) not in used:
                        used.add(("u", cell))
                        ev.append(dict(coin=coin, kind="up", k=k, fwd=c[t+H]/c[t]-1,
                                       marg=c[t]/Hh - 1, reg=trend[t]+"_"+agit[t]))
    g = pd.DataFrame(rows)
    drift = g.groupby("coin")["fwd"].mean()
    g["ex"] = g["fwd"] - g["coin"].map(drift)
    E = pd.DataFrame(ev)
    E["ex"] = E["fwd"] - E["coin"].map(drift)
    E["kb"] = pd.cut(E["k"], [0, 1, 2, 3, 100], labels=["1", "2", "3", "4+"])
    out = {}
    out["grid by regime"] = summ(g, "reg")
    out["signal cases by regime"] = summ(g[g.sig == 1], "reg")
    g["p5q"] = g.groupby("reg")["past5"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop") if s.notna().sum() > 10 else np.nan)
    out["regime x past5 quintile t"] = g.pivot_table(index="reg", columns="p5q", values="ex", aggfunc=tstat).round(2)
    out["regime x past5 quintile mean"] = g.pivot_table(index="reg", columns="p5q", values="ex", aggfunc="mean").round(4)
    out["weekday"] = summ(g, "wd")
    out["breaks by kind x touches"] = summ(E, ["kind", "kb"])
    out["down breaks by regime"] = summ(E[E.kind == "down"], "reg")
    out["up breaks by regime"] = summ(E[E.kind == "up"], "reg")
    out["down breaks regime x touches>=3 t"] = E[E.kind == "down"].assign(m=E["k"] >= 3).pivot_table(index="reg", columns="m", values="ex", aggfunc=tstat).round(2)
    out["down breaks regime x touches>=3 mean"] = E[E.kind == "down"].assign(m=E["k"] >= 3).pivot_table(index="reg", columns="m", values="ex", aggfunc=["mean", "count"]).round(4)
    return out
