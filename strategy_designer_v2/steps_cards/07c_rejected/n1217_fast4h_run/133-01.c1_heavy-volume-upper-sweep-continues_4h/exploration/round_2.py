def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    H = [1, 2, 3, 6]
    for coin, wins in data["bars"].items():
        drift = {}
        for h in H:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr.append(c[idx + h] / c[idx] - 1)
            drift[h] = np.concatenate(rr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            hi, lo, cl, vol = b["high"].values, b["low"].values, b["close"].values, b["volume"]
            ph = b["high"].shift(1).rolling(6).max().values
            pl = b["low"].shift(1).rolling(6).min().values
            vr = (vol / vol.shift(1).rolling(30).mean()).values
            atr = (b["high"] - b["low"]).shift(1).rolling(30).mean().values
            ts = pd.to_datetime(b["timestamp"])
            n = len(b)
            for h in H:
                for i in range(0, n - h, h):
                    if np.isnan(ph[i]) or np.isnan(atr[i]):
                        continue
                    if hi[i] > ph[i] and cl[i] < ph[i]:
                        kind = "up_sweep"; depth = (hi[i] - ph[i]) / atr[i]; back = (ph[i] - cl[i]) / atr[i]
                    elif lo[i] < pl[i] and cl[i] > pl[i]:
                        kind = "dn_sweep"; depth = (pl[i] - lo[i]) / atr[i]; back = (cl[i] - pl[i]) / atr[i]
                    else:
                        continue
                    r = cl[i + h] / cl[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, kind=kind, ret=r, ex=r - drift[h], depth=depth,
                                     back=back, vr=vr[i], trend=b["regime_trend"].iloc[i],
                                     agit=b["regime_agitation"].iloc[i], day=ts.iloc[i].floor("D"),
                                     year=ts.iloc[i].year, wn=int(str(w)[1:])))
    d = pd.DataFrame(rows).dropna(subset=["ex"])

    def tcl(g):
        m = g["ex"].mean()
        dev = (g["ex"] - m).groupby(g["day"]).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / max(G - 1, 1)) / len(g)
        return pd.Series(dict(n=len(g), days=G, mean_ex_pct=100 * m, t=m / se if se > 0 else np.nan))

    f = d[d.trend == "falling"]
    out["falling: kind x h"] = f.groupby(["kind", "h"]).apply(tcl).round(3)
    out["falling: kind x agit h3"] = f[f.h == 3].groupby(["kind", "agit"]).apply(tcl).round(3)
    f3 = f[f.h == 3].copy()
    for col in ["depth", "back", "vr"]:
        f3[col + "_q"] = f3.groupby("kind")[col].transform(lambda x: pd.qcut(x, 3, labels=False, duplicates="drop"))
        out["falling h3 by " + col + " tercile"] = f3.groupby(["kind", col + "_q"]).apply(tcl).round(3)
    f3["half"] = np.where(f3.wn <= 9, "w1-9", "w10-18")
    out["falling h3 by window half"] = f3.groupby(["kind", "half"]).apply(tcl).round(3)
    out["falling h3 by year"] = f3.groupby(["kind", "year"]).apply(tcl).round(3)
    # regression slope of excess on depth and back (in usual-range units), up sweeps in falling, h3
    for k in ["up_sweep", "dn_sweep"]:
        g = f3[f3.kind == k]
        out[k + " falling corr ex~depth, ex~back, ex~vr"] = pd.Series(
            {c: g["ex"].corr(g[c], method="spearman") for c in ["depth", "back", "vr"]}).round(4)
    a3 = d[d.h == 3].copy()
    for col in ["back"]:
        a3[col + "_q"] = a3.groupby("kind")[col].transform(lambda x: pd.qcut(x, 4, labels=False, duplicates="drop"))
        out["all h3 by back (range units) quartile"] = a3.groupby(["kind", col + "_q"]).apply(tcl).round(3)
    return out
