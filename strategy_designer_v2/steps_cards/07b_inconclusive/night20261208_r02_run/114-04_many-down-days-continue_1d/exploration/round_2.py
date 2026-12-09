import numpy as np, pandas as pd

def explore(data):
    H = 14
    drift = {}
    for coin, ws in data["bars"].items():
        rs = []
        for w, b in ws.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                rs.append(c[i + H] / c[i] - 1)
        drift[coin] = np.mean(rs)
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            dr = np.r_[np.nan, c[1:] / c[:-1] - 1]
            for i in range(0, n - H, H):
                if i < 28:
                    continue
                win = dr[i - 27:i + 1]
                r28 = c[i] / c[i - 28] - 1
                sgn = np.sign(r28)
                if sgn == 0:
                    continue
                same = win[np.sign(win) == sgn]
                share_same = len(same) / 28.0
                ab = np.sort(np.abs(same))[::-1]
                smooth = 1 - ab[:3].sum() / ab.sum() if ab.sum() > 0 else 0
                r = c[i + H] / c[i] - 1
                rows.append(dict(coin=coin, w=w, ts=b["timestamp"].iloc[i], sgn=sgn, r28=r28,
                                 share=share_same, smooth=smooth,
                                 ex=sgn * (r - drift[coin]), f=b["forecast"].iloc[i],
                                 trend=b["regime_trend"].iloc[i]))
    d = pd.DataFrame(rows)
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")

    def tday(g):
        N = len(g); m = g["ex"].mean()
        dev = g.assign(dv=g["ex"] - m).groupby("day")["dv"].sum()
        D = len(dev)
        se = np.sqrt((dev ** 2).sum() * D / max(D - 1, 1)) / N
        return pd.Series(dict(n=N, days=D, mean=m, t=m / se if se > 0 else np.nan))

    out = {}
    out["all grid: by side of 28d move"] = d.groupby("sgn").apply(tday)
    for s, name in [(-1, "falls"), (1, "rises")]:
        g = d[d.sgn == s].copy()
        g["sh_q"] = pd.qcut(g["share"].rank(method="first"), 4, labels=False)
        g["sm_q"] = pd.qcut(g["smooth"].rank(method="first"), 4, labels=False)
        out[name + ": by same-way day share quartile (3=most)"] = g.groupby("sh_q").apply(tday)
        out[name + ": by smoothness quartile (3=smoothest)"] = g.groupby("sm_q").apply(tday)
        # within |r28| tercile, smooth half minus jumpy half
        g["mq"] = pd.qcut(g["r28"].abs().rank(method="first"), 3, labels=False)
        g["smhalf"] = g.groupby("mq")["smooth"].transform(lambda x: (x > x.median()).astype(int))
        out[name + ": size tercile x smooth half"] = g.groupby(["mq", "smhalf"]).apply(tday)
        gn = g[g.coin != "DOGEUSD"]
        out[name + " no DOGE: by smoothness quartile"] = gn.groupby("sm_q").apply(tday)
    fz = d[(d.sgn == -1)]
    out["falls: forecast<0 vs not, no DOGE"] = fz[fz.coin != "DOGEUSD"].groupby(fz["f"] < 0).apply(tday)
    return out
