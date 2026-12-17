def explore(data):
    import numpy as np, pandas as pd
    H = [1, 3, 5, 10]
    rows = []
    allret = {h: {} for h in H}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values.astype(float); lo = b["low"].values.astype(float)
            fcst = pd.to_numeric(b["forecast"], errors="coerce").values
            n = len(c)
            sw = np.full(n, np.nan)
            for i in range(2, n - 2):
                if lo[i] < lo[i-1] and lo[i] < lo[i-2] and lo[i] < lo[i+1] and lo[i] < lo[i+2]:
                    sw[i] = lo[i]
            depth = np.full(n, np.nan); touches = np.full(n, np.nan); since = np.full(n, np.nan)
            Lser = np.full(n, np.nan)
            for t in range(n):
                idx = [i for i in range(max(0, t-90), t-1) if not np.isnan(sw[i]) and i + 2 <= t]
                if not idx: continue
                levs = np.array([sw[i] for i in idx])
                above = levs[levs >= c[t]]
                if len(above) == 0:
                    depth[t] = 0.0; continue
                L = above.min(); Lser[t] = L
                depth[t] = (L - c[t]) / L
                touches[t] = np.sum(np.abs(levs - L) / L < 0.02)
                k = 0
                while t-k-1 >= 0 and c[t-k-1] < L: k += 1
                since[t] = k
            # step-5-like cases: forecast drop >= 2 from least-short level since last bet
            case = np.zeros(n, bool)
            ref = 0.0
            for h0 in [5]:
                cell_done = set()
                for t in range(n):
                    f = fcst[t]
                    if np.isnan(f) or f == 0: ref = 0.0; continue
                    ref = max(ref, f) if not case.any() else ref
                    if ref - f >= 2 and (t // 5) not in cell_done:
                        case[t] = True; cell_done.add(t // 5); ref = f
                    else:
                        ref = max(ref, f)
            reg = (b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)).values
            for h in H:
                for t in range(0, n - h, h):
                    allret[h].setdefault(coin, []).append(c[t+h] / c[t] - 1)
                for t in range(n - h):
                    rows.append(dict(coin=coin, w=w, h=h, t=t, grid=(t % h == 0),
                                     day=str(b["timestamp"].iloc[t])[:10], reg=reg[t],
                                     depth=depth[t], touches=touches[t], since=since[t],
                                     case=case[t], f=fcst[t], r=c[t+h] / c[t] - 1))
    df = pd.DataFrame(rows)
    mu = {(h, k): np.mean(v) for h in H for k, v in allret[h].items()}
    df["u"] = df["r"] - [mu[(h, k)] for h, k in zip(df.h, df.coin)]
    def ct(g):
        s = g.groupby("day")["u"].sum(); K = len(s); m = g["u"].mean()
        cnt = g.groupby("day").size()
        if K < 3: return pd.Series(dict(n=len(g), days=K, mean=m, t=np.nan))
        se = np.sqrt(((s - m * cnt) ** 2).sum() * K / (K - 1)) / len(g)
        return pd.Series(dict(n=len(g), days=K, mean=m, t=m / se if se > 0 else np.nan))
    out = {}
    fc = df[(df.reg == "falling calm")]
    cs = fc[fc.case]
    out["step5-like cases (long sign) by h"] = cs.groupby("h").apply(ct).round(4)
    out["cases: share fresh(since0), median depth, median since"] = pd.Series(dict(
        n5=int((cs.h == 5).sum()), share_since0=(cs[cs.h == 5].since == 0).mean(),
        share_nobreak=(cs[cs.h == 5].depth == 0).mean(), med_depth=cs[cs.h == 5].depth.median(),
        med_since=cs[cs.h == 5].since.median()))
    g = fc[fc.grid & (fc.depth > 0)].copy()
    g["sinceq"] = pd.cut(g.since, [-1, 0, 3, 10, 1000], labels=["0", "1-3", "4-10", ">10"])
    out["fc break: days since close went under (h5,h10)"] = g[g.h.isin([5, 10])].groupby(["sinceq", "h"]).apply(ct).round(4)
    g["tc"] = g.touches.clip(upper=3)
    out["fc break touches x h"] = g.groupby(["tc", "h"]).apply(ct).round(4)
    a = df[df.grid & (df.depth > 0)].copy(); a["tc"] = a.touches.clip(upper=3)
    a["trend"] = a.reg.str.split().str[0]
    out["all regimes touches x trend h5"] = a[a.h == 5].groupby(["trend", "tc"]).apply(ct).round(4)
    out["all regimes touches h10"] = a[a.h == 10].groupby("tc").apply(ct).round(4)
    gf = fc[fc.grid & fc.f.notna()].copy()
    gf["fq"] = pd.cut(gf.f, [-25, -10, -3, -0.01, 0.01, 25], labels=["<-10", "-10..-3", "-3..0", "0", ">0"])
    out["fc grid by forecast bucket h5"] = gf[gf.h == 5].groupby("fq").apply(ct).round(4)
    return out
