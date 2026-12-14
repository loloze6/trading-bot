def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        rets = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            r = c[1:] / c[:-1] - 1
            rets.append(r)
        drift[coin] = np.concatenate(rets).mean() if rets else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            v = b["volume"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            z = r / sd
            vr = v / v.rolling(20).mean()
            ca = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            day = pd.to_datetime(b["timestamp"]).dt.floor("D")
            n = len(b)
            for t in range(n - 1):
                if not ca.iloc[t] or not (z.iloc[t] >= 2):
                    continue
                f = {}
                for h in (1, 2, 3, 5):
                    if t + h < n:
                        f[h] = -(c.iloc[t + h] / c.iloc[t] - 1) + drift[coin] * h
                    else:
                        f[h] = np.nan
                rows.append(dict(coin=coin, win=w, year=yr.iloc[t], day=day.iloc[t],
                                 z=z.iloc[t], vr=vr.iloc[t], ret=r.iloc[t],
                                 alloc=b["postRebalance_current_allocation"].iloc[t],
                                 x1=f[1], x2=f[2], x3=f[3], x5=f[5]))
    d = pd.DataFrame(rows)
    out = {}
    out["n cases"] = len(d)
    out["by coin"] = d.groupby("coin")[["x1", "x3"]].agg(["count", "mean"])
    out["by year"] = d.groupby("year")[["x1", "x3"]].agg(["count", "mean"])
    hz = {}
    for h in ("x1", "x2", "x3", "x5"):
        s = d[h].dropna()
        hz[h] = dict(n=len(s), mean=s.mean(), t=s.mean() / (s.std() / np.sqrt(len(s))), share_pos=(s > 0).mean())
    out["by horizon"] = pd.DataFrame(hz).T
    d["vq"] = pd.qcut(d["vr"], 3, labels=["light", "mid", "heavy"])
    out["by volume tercile"] = d.groupby("vq")[["x1", "x2", "x3"]].agg(["count", "mean"])
    d["zq"] = pd.qcut(d["z"], 3, labels=["z low", "z mid", "z high"])
    out["by spike tercile"] = d.groupby("zq")[["x1", "x3"]].agg(["count", "mean"])
    out["held position share"] = (d["alloc"] < 0).mean()
    out["corr vr x1"] = d[["vr", "x1"]].corr().iloc[0, 1]
    out["corr z x1"] = d[["z", "x1"]].corr().iloc[0, 1]
    out["median x1"] = d["x1"].median()
    out["share x1 > 0"] = (d["x1"] > 0).mean()
    top = d["x1"].sort_values(ascending=False)
    out["x1 mean without top 3"] = d["x1"].drop(top.index[:3]).mean()
    return out
