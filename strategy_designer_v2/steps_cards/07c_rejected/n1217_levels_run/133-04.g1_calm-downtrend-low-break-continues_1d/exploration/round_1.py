def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5, 10, 20]
    rows = []
    allret = {h: {} for h in H}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float); lo = b["low"].values.astype(float)
            n = len(c)
            # swing lows (2-bar fractal), known at i+2
            sw = np.full(n, np.nan)
            for i in range(2, n - 2):
                if lo[i] < lo[i-1] and lo[i] < lo[i-2] and lo[i] < lo[i+1] and lo[i] < lo[i+2]:
                    sw[i] = lo[i]
            depth = np.full(n, np.nan); touches = np.full(n, np.nan); fresh = np.zeros(n, bool)
            for t in range(n):
                idx = [i for i in range(max(0, t-90), t-1) if not np.isnan(sw[i]) and i + 2 <= t - 1 + 1 and i+2 < t+1]
                levs = np.array([sw[i] for i in idx if i + 2 <= t]) if idx else np.array([])
                if len(levs) < 1:
                    continue
                above = levs[levs >= c[t]]
                if len(above) == 0:
                    depth[t] = 0.0; continue
                L = above.min()
                depth[t] = (L - c[t]) / L
                touches[t] = np.sum(np.abs(levs - L) / L < 0.02)
                fresh[t] = t > 0 and c[t-1] >= L
            reg = (b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)).values
            for h in H:
                for t in range(0, n - h, h):
                    r = c[t+h] / c[t] - 1
                    allret[h].setdefault(coin, []).append(r)
                    rows.append(dict(coin=coin, w=w, h=h, t=t, day=str(b["timestamp"].iloc[t])[:10],
                                     year=str(b["timestamp"].iloc[t])[:4], reg=reg[t], trend=reg[t].split()[0],
                                     depth=depth[t], touches=touches[t], fresh=fresh[t], r=r))
    df = pd.DataFrame(rows)
    mu = {(h, k): np.mean(v) for h in H for k, v in allret[h].items()}
    df["u"] = df["r"] - [mu[(h, k)] for h, k in zip(df.h, df.coin)]
    def ct(g, col="u"):
        s = g.groupby("day")[col].sum(); K = len(s)
        if K < 3: return pd.Series(dict(n=len(g), days=K, mean=g[col].mean(), t=np.nan))
        m = g[col].mean(); se = np.sqrt((s - s.mean() * 0 - m * g.groupby("day").size()).pow(2).sum() * K / (K - 1)) / len(g)
        return pd.Series(dict(n=len(g), days=K, mean=m, t=m / se if se > 0 else np.nan))
    br = df[df.depth > 0]
    out = {}
    out["break by regime x h (u, long sign)"] = br.groupby(["reg", "h"]).apply(ct).unstack("h")["t"].round(2)
    out["break by regime x h mean u"] = br.groupby(["reg", "h"]).apply(ct).unstack("h")["mean"].round(4)
    fc = br[br.reg == "falling calm"].copy()
    fc["dq"] = pd.qcut(fc.depth, 3, labels=["shallow", "mid", "deep"])
    out["fc depth tercile x h"] = fc.groupby(["dq", "h"]).apply(ct).round(4)
    out["fc touches x h5"] = fc[fc.h == 5].assign(tc=fc.touches.clip(upper=3)).groupby("tc").apply(ct).round(4)
    out["fc fresh x h"] = fc.groupby(["fresh", "h"]).apply(ct).round(4)
    out["fc coin h5"] = fc[fc.h == 5].groupby("coin").apply(ct).round(4)
    out["fc year h5"] = fc[fc.h == 5].groupby("year").apply(ct).round(4)
    nb = df[(df.depth == 0)]
    out["no-break by regime h5"] = nb[nb.h == 5].groupby("reg").apply(ct).round(4)
    out["break all regimes touches h5"] = br[br.h == 5].assign(tc=br.touches.clip(upper=3)).groupby("tc").apply(ct).round(4)
    return out
