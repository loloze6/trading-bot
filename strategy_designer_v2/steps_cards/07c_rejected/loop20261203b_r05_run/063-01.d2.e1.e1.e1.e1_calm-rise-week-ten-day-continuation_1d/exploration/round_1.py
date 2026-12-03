import numpy as np
import pandas as pd

def explore(data):
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, wins in bars.items():
        dr = {}
        for h in [1, 3, 5, 10, 20]:
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals.extend(list(c[idx + h] / c[idx] - 1))
            dr[h] = np.mean(vals) if vals else np.nan
        drift[coin] = dr
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            s5 = (c / c.shift(5) - 1) / (sd * np.sqrt(5))
            s1 = r1 / sd
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            year = pd.to_datetime(b["timestamp"]).dt.year
            for h in [1, 3, 5, 10, 20]:
                fwd = c.shift(-h) / c - 1
                for pos in range(0, len(b) - h, h):
                    if not inreg.iloc[pos] or np.isnan(s5.iloc[pos]) or np.isnan(fwd.iloc[pos]):
                        continue
                    rows.append(dict(coin=coin, win=w, year=year.iloc[pos], h=h,
                                     day=str(b["timestamp"].iloc[pos])[:10],
                                     s5=s5.iloc[pos], s1=s1.iloc[pos],
                                     fwd=fwd.iloc[pos], ex=fwd.iloc[pos] - drift[coin][h]))
    df = pd.DataFrame(rows)

    def cl_slope(d, x):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 10:
            return (len(d), np.nan, np.nan)
        X = np.column_stack([np.ones(len(d)), d[x].values])
        y = d["ex"].values
        XtX = np.linalg.inv(X.T @ X)
        beta = XtX @ X.T @ y
        e = y - X @ beta
        meat = np.zeros((2, 2))
        for _, g in pd.Series(range(len(d)), index=d["day"].values).groupby(level=0):
            ix = g.values
            u = X[ix].T @ e[ix]
            meat += np.outer(u, u)
        V = XtX @ meat @ XtX
        return (len(d), beta[1], beta[1] / np.sqrt(V[1, 1]))

    out = {}
    slopes = []
    for h in [1, 3, 5, 10, 20]:
        for x in ["s5", "s1"]:
            n, b_, t = cl_slope(df[df.h == h], x)
            slopes.append(dict(h=h, signal=x, n=n, slope_bps_per_unit=b_ * 1e4, t=t))
    out["slopes by horizon and signal"] = pd.DataFrame(slopes)

    q = []
    for h in [5, 10, 20]:
        d = df[df.h == h].copy()
        d["q"] = pd.qcut(d["s5"], 5, labels=False)
        g = d.groupby("q").agg(n=("ex", "size"), s5=("s5", "mean"), ex_mean=("ex", "mean"),
                               ex_sd=("ex", "std"), fwd_mean=("fwd", "mean"))
        g["t"] = g.ex_mean / (g.ex_sd / np.sqrt(g.n))
        g["h"] = h
        q.append(g.reset_index())
    out["s5 quintiles"] = pd.concat(q)[["h", "q", "n", "s5", "ex_mean", "t", "fwd_mean"]]

    q1 = []
    for h in [3, 5, 10]:
        d = df[df.h == h].copy()
        d["q"] = pd.qcut(d["s1"], 5, labels=False)
        g = d.groupby("q").agg(n=("ex", "size"), s1=("s1", "mean"), ex_mean=("ex", "mean"),
                               ex_sd=("ex", "std"))
        g["t"] = g.ex_mean / (g.ex_sd / np.sqrt(g.n))
        g["h"] = h
        q1.append(g.reset_index())
    out["s1 quintiles"] = pd.concat(q1)[["h", "q", "n", "s1", "ex_mean", "t"]]

    pc = []
    for coin in df.coin.unique():
        n, b_, t = cl_slope(df[(df.h == 10) & (df.coin == coin)], "s5")
        d = df[(df.h == 10) & (df.coin == coin)]
        pc.append(dict(coin=coin, n=n, slope_bps=b_ * 1e4, t=t, ex_mean=d.ex.mean(), fwd_mean=d.fwd.mean()))
    out["by coin h10 s5"] = pd.DataFrame(pc)

    py = []
    for y in sorted(df.year.unique()):
        n, b_, t = cl_slope(df[(df.h == 10) & (df.year == y)], "s5")
        d = df[(df.h == 10) & (df.year == y)]
        py.append(dict(year=y, n=n, slope_bps=b_ * 1e4, t=t, ex_mean=d.ex.mean()))
    out["by year h10 s5"] = pd.DataFrame(py)

    sd_ = []
    for h in [5, 10]:
        d = df[df.h == h]
        for nm, m in [("pos", d.s5 > 0), ("neg", d.s5 < 0)]:
            n, b_, t = cl_slope(d[m], "s5")
            sd_.append(dict(h=h, side=nm, n=n, slope_bps=b_ * 1e4, t=t,
                            ex_mean=d[m].ex.mean(), fwd_mean=d[m].fwd.mean()))
    out["by sign of s5"] = pd.DataFrame(sd_)
    return out
