import numpy as np
import pandas as pd
from scipy import stats

def explore(data):
    rows = []
    hs = [3, 5, 10, 20]
    drift = {}
    for coin, wins in data["bars"].items():
        for h in hs:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rr) if rr else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            ret = c.pct_change()
            sd = ret.rolling(20).std()
            hi3 = b["high"].rolling(3).max()
            lo3 = b["low"].rolling(3).min()
            r3 = (hi3 - lo3) / c / sd
            ret3 = c / c.shift(3) - 1
            ret20 = c / c.shift(20) - 1
            pos3 = (c - lo3) / (hi3 - lo3)
            inreg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for h in hs:
                for i in range(0, n - h, h):
                    if not inreg.iloc[i] or np.isnan(r3.iloc[i]) or np.isnan(ret20.iloc[i]):
                        continue
                    fr = c.iloc[i + h] / c.iloc[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, r3=r3.iloc[i], ret3=ret3.iloc[i],
                                     ret20=ret20.iloc[i], pos3=pos3.iloc[i],
                                     ret20sd=ret20.iloc[i] / (sd.iloc[i] * np.sqrt(20)),
                                     ex=fr - drift[(coin, h)], tot=fr))
    df = pd.DataFrame(rows)
    out = {}
    res = []
    for h in hs:
        d = df[df.h == h].copy()
        d["r3z"] = (d.r3 - d.r3.mean()) / d.r3.std()
        d["r20z"] = (d.ret20sd - d.ret20sd.mean()) / d.ret20sd.std()
        d["inter"] = d.r3z * d.r20z
        d["r3up"] = d.r3z * (d.ret3 > 0)
        d["r3dn"] = d.r3z * (d.ret3 <= 0)
        for name, X in [("r3", ["r3z"]), ("r20", ["r20z"]), ("r3+r20+int", ["r3z", "r20z", "inter"]),
                        ("r3 up/down", ["r3up", "r3dn"])]:
            A = np.column_stack([np.ones(len(d))] + [d[x].values for x in X])
            y = d.ex.values
            beta, *_ = np.linalg.lstsq(A, y, rcond=None)
            e = y - A @ beta
            s2 = e @ e / (len(y) - A.shape[1])
            se = np.sqrt(np.diag(s2 * np.linalg.inv(A.T @ A)))
            for k, x in enumerate(X):
                res.append(dict(h=h, model=name, var=x, beta=round(beta[k + 1], 4), t=round(beta[k + 1] / se[k + 1], 2), n=len(d)))
    out["regressions"] = pd.DataFrame(res)
    for h in [5, 10]:
        d = df[df.h == h].copy()
        d["upd"] = np.where(d.ret3 > 0, "3d up", "3d down")
        d["q"] = pd.qcut(d.r3, 3, labels=["lo", "mid", "hi"])
        out[f"h{h} r3 tercile x 3d direction"] = d.pivot_table(index="upd", columns="q", values="ex", aggfunc=["mean", "count"]).round(4)
        d["r20"] = pd.qcut(d.ret20sd, 2, labels=["low20", "high20"])
        out[f"h{h} r3 tercile x 20d strength half"] = d.pivot_table(index="r20", columns="q", values="ex", aggfunc=["mean", "count"]).round(4)
        out[f"h{h} by 20d-strength tercile"] = d.groupby(pd.qcut(d.ret20sd, 3, labels=["lo", "mid", "hi"]))["ex"].agg(["mean", "count"]).round(4)
    return out
