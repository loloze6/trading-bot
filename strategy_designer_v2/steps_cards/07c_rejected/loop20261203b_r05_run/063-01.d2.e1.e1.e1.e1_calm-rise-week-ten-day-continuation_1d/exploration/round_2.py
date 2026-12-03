import numpy as np
import pandas as pd

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        dr = {}
        for h in [5, 10, 20]:
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                vals.extend(list(c[idx + h] / c[idx] - 1))
            dr[h] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r1 = c.pct_change()
            sd = r1.rolling(20).std()
            sig = {}
            for p in [5, 10, 20]:
                sig[f"s{p}"] = (c / c.shift(p) - 1) / (sd * np.sqrt(p))
            fc = b["forecast"]
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for h in [5, 10, 20]:
                fwd = c.shift(-h) / c - 1
                for pos in range(0, len(b) - h, h):
                    if not inreg.iloc[pos] or np.isnan(fwd.iloc[pos]):
                        continue
                    r = dict(coin=coin, h=h, day=str(b["timestamp"].iloc[pos])[:10],
                             fc=fc.iloc[pos], fwd=fwd.iloc[pos], ex=fwd.iloc[pos] - dr[h])
                    for k, v in sig.items():
                        r[k] = v.iloc[pos]
                    rows.append(r)
    df = pd.DataFrame(rows)

    def cl(d, x):
        d = d.dropna(subset=[x, "ex"]).reset_index(drop=True)
        if len(d) < 10:
            return (len(d), np.nan, np.nan)
        X = np.column_stack([np.ones(len(d)), d[x].values])
        y = d["ex"].values
        XtX = np.linalg.inv(X.T @ X)
        beta = XtX @ X.T @ y
        e = y - X @ beta
        meat = np.zeros((2, 2))
        for _, ix in d.groupby("day").indices.items():
            u = X[ix].T @ e[ix]
            meat += np.outer(u, u)
        V = XtX @ meat @ XtX
        return (len(d), beta[1] * 1e4, beta[1] / np.sqrt(V[1, 1]))

    out = {}
    res = []
    for h in [5, 10, 20]:
        d = df[df.h == h]
        for x in ["fc", "s5", "s10", "s20"]:
            n, b_, t = cl(d, x)
            res.append(dict(h=h, x=x, n=n, slope_bps=b_, t=t))
            dp = d[d[x] > 0]
            n, b_, t = cl(dp, x)
            res.append(dict(h=h, x=x + "_pos_only", n=n, slope_bps=b_, t=t))
    out["slopes all and positive only"] = pd.DataFrame(res)

    d = df[df.h == 10].dropna(subset=["fc", "s5"])
    out["corr fc vs s5 h10"] = float(np.corrcoef(d.fc, d.s5)[0, 1])
    d = d.copy()
    d["q"] = pd.qcut(d["fc"], 5, labels=False, duplicates="drop")
    g = d.groupby("q").agg(n=("ex", "size"), fc=("fc", "mean"), s5=("s5", "mean"), ex=("ex", "mean"), sdv=("ex", "std"))
    g["t"] = g.ex / (g.sdv / np.sqrt(g.n))
    out["fc quintiles h10"] = g

    q = []
    for h in [5, 10]:
        for x in ["s10", "s20"]:
            dd = df[df.h == h].dropna(subset=[x]).copy()
            dd["q"] = pd.qcut(dd[x], 4, labels=False)
            g = dd.groupby("q").agg(n=("ex", "size"), xm=(x, "mean"), ex=("ex", "mean"), sdv=("ex", "std"))
            g["t"] = g.ex / (g.sdv / np.sqrt(g.n))
            g["h"] = h; g["x"] = x
            q.append(g.reset_index())
    out["s10 s20 quartiles"] = pd.concat(q)[["h", "x", "q", "n", "xm", "ex", "t"]]

    pc = []
    d5 = df[df.h == 5]
    for coin in d5.coin.unique():
        dc = d5[(d5.coin == coin) & (d5.s5 > 0)]
        n, b_, t = cl(dc, "s5")
        pc.append(dict(coin=coin, n=n, slope_bps=b_, t=t, ex_pos=dc.ex.mean(),
                       ex_neg=d5[(d5.coin == coin) & (d5.s5 < 0)].ex.mean()))
    out["by coin h5 positive s5"] = pd.DataFrame(pc)

    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if t is None or len(t) == 0:
                continue
            tr.append(t[["side", "net_profit_loss_percent"]])
    if tr:
        T = pd.concat(tr)
        out["trades by side"] = T.groupby("side")["net_profit_loss_percent"].agg(["size", "mean", "median"])
    return out
