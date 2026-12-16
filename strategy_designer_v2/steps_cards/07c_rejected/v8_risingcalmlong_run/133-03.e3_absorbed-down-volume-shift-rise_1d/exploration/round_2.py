import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        drift = {}
        for h in (5, 10):
            rets = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                rets.extend(list(c[idx + h] / c[idx] - 1))
            drift[h] = np.mean(rets) if rets else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]; v = df["volume"]
            d = c.diff()
            upv = (v * (d > 0)).astype(float)
            s10 = upv.rolling(10).sum() / v.rolling(10).sum()
            s20 = upv.rolling(20).sum() / v.rolling(20).sum()
            s5 = upv.rolling(5).sum() / v.rolling(5).sum()
            cnt10 = (d > 0).rolling(10).mean()
            s20p = s20.shift(10)
            chg = s10 - s20p
            r10 = c / c.shift(10) - 1
            r20 = c / c.shift(20) - 1
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            ts = pd.to_datetime(df["timestamp"])
            for h in (5, 10):
                idx = np.arange(0, len(df) - h, h)
                for i in idx:
                    if not rc.iloc[i] or np.isnan(chg.iloc[i]) or np.isnan(r20.iloc[i]):
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, day=ts.iloc[i].normalize(),
                                     chg=chg.iloc[i], s10=s10.iloc[i], s20=s20.iloc[i], s5=s5.iloc[i],
                                     cnt10=cnt10.iloc[i], tilt=s10.iloc[i] - cnt10.iloc[i],
                                     r10=r10.iloc[i], r20=r20.iloc[i], abschg=abs(chg.iloc[i]),
                                     ex=fr - drift[h], fr=fr, year=ts.iloc[i].year))
    R = pd.DataFrame(rows)
    out = {}

    def clus(s, xs):
        X = np.column_stack([np.ones(len(s))] + [s[x].values for x in xs])
        y = s.ex.values
        XtX = np.linalg.inv(X.T @ X)
        b = XtX @ X.T @ y
        e = y - X @ b
        G = s.day.nunique()
        meat = np.zeros((X.shape[1], X.shape[1]))
        for _, ix in s.groupby("day").indices.items():
            u = (X[ix] * e[ix][:, None]).sum(0)
            meat += np.outer(u, u)
        V = XtX @ meat @ XtX * G / (G - 1)
        return b, b / np.sqrt(np.diag(V)), G

    res = []
    for h in (5, 10):
        s = R[R.h == h]
        for xs in (["s10"], ["s20"], ["s5"], ["cnt10"], ["tilt"], ["abschg"], ["chg"],
                   ["r10"], ["r20"], ["s10", "r10"], ["s20", "r20"], ["tilt", "r10"]):
            b, t, G = clus(s, xs)
            res.append(dict(h=h, x="+".join(xs), n=len(s), days=G,
                            b1=b[1], t1=t[1], b2=(b[2] if len(b) > 2 else np.nan),
                            t2=(t[2] if len(t) > 2 else np.nan)))
    out["day-clustered regressions"] = pd.DataFrame(res)

    s = R[R.h == 5].copy()
    s["q"] = pd.qcut(s.s20, 5, labels=False)
    out["s20 quintiles h5"] = s.groupby("q").agg(n=("ex", "size"), s20=("s20", "mean"),
        ex=("ex", "mean"), fr=("fr", "mean"), up=("fr", lambda x: (x > 0).mean()))
    s10_ = R[R.h == 10].copy()
    s10_["q"] = pd.qcut(s10_.s20, 4, labels=False)
    out["s20 quartiles h10"] = s10_.groupby("q").agg(n=("ex", "size"), s20=("s20", "mean"),
        ex=("ex", "mean"), up=("fr", lambda x: (x > 0).mean()))

    pc = []
    for (coin), g in s.groupby("coin"):
        if len(g) > 8:
            sl = stats.linregress(g.s20, g.ex)
            pc.append(dict(coin=coin, n=len(g), slope=sl.slope, t=sl.slope / sl.stderr))
    out["per coin h5 slope on s20"] = pd.DataFrame(pc)
    py = []
    for y, g in s.groupby("year"):
        if len(g) > 8:
            sl = stats.linregress(g.s20, g.ex)
            py.append(dict(year=y, n=len(g), slope=sl.slope, t=sl.slope / sl.stderr))
    out["per year h5 slope on s20"] = pd.DataFrame(py)
    out["corr s20 r20"] = float(np.corrcoef(s.s20, s.r20)[0, 1])
    return out
