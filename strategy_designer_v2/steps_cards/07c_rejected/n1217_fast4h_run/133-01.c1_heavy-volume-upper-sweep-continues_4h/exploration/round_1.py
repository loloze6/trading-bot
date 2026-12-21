def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    H = [1, 3, 6, 12]
    for coin, wins in data["bars"].items():
        # coin mean h-return over all windows (non-overlapping grid)
        drift = {}
        for h in H:
            rr = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr.append(c[idx + h] / c[idx] - 1)
            drift[h] = np.concatenate(rr).mean() if rr else 0.0
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            hi, lo, cl, op, vol = b["high"], b["low"], b["close"], b["open"], b["volume"]
            ph = hi.shift(1).rolling(6).max()
            pl = lo.shift(1).rolling(6).min()
            vr = vol / vol.shift(1).rolling(30).mean()
            rng = (hi - lo).replace(0, np.nan)
            ts = pd.to_datetime(b["timestamp"])
            n = len(b)
            for h in H:
                c = cl.values
                fwd = np.full(n, np.nan)
                fwd[: n - h] = c[h:] / c[: n - h] - 1
                for i in range(0, n - h, h):
                    if np.isnan(ph.iloc[i]) if hasattr(ph, "iloc") else True:
                        continue
                    kind = None
                    if hi.iloc[i] > ph.iloc[i]:
                        kind = "up_sweep" if cl.iloc[i] < ph.iloc[i] else "up_break"
                        depth = (hi.iloc[i] - ph.iloc[i]) / ph.iloc[i]
                        back = (ph.iloc[i] - cl.iloc[i]) / ph.iloc[i]
                    elif lo.iloc[i] < pl.iloc[i]:
                        kind = "dn_sweep" if cl.iloc[i] > pl.iloc[i] else "dn_break"
                        depth = (pl.iloc[i] - lo.iloc[i]) / pl.iloc[i]
                        back = (cl.iloc[i] - pl.iloc[i]) / pl.iloc[i]
                    if kind is None:
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, kind=kind, ret=fwd[i], ex=fwd[i] - drift[h],
                                     depth=depth, back=back, vr=vr.iloc[i],
                                     clpos=(cl.iloc[i] - lo.iloc[i]) / rng.iloc[i],
                                     trend=b["regime_trend"].iloc[i], agit=b["regime_agitation"].iloc[i],
                                     day=ts.iloc[i].floor("D"), year=ts.iloc[i].year))
    d = pd.DataFrame(rows).dropna(subset=["ex"])

    def tcl(g):
        s = g.groupby("day")["ex"].sum()
        m = g["ex"].mean()
        dev = (g["ex"] - m).groupby(g["day"]).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / max(G - 1, 1)) / len(g)
        return pd.Series(dict(n=len(g), days=G, mean_ex_pct=100 * m, t=m / se if se > 0 else np.nan,
                              mean_ret_pct=100 * g["ret"].mean()))

    out["by kind and horizon"] = d.groupby(["kind", "h"]).apply(tcl).round(3)
    s3 = d[d.h == 3]
    out["h3 by kind x trend"] = s3.groupby(["kind", "trend"]).apply(tcl).round(3)
    out["h3 by kind x agit"] = s3.groupby(["kind", "agit"]).apply(tcl).round(3)
    sw = s3[s3.kind.isin(["up_sweep", "dn_sweep"])].copy()
    sw["vr_q"] = sw.groupby("kind")["vr"].transform(lambda x: pd.qcut(x, 4, labels=False, duplicates="drop"))
    sw["depth_q"] = sw.groupby("kind")["depth"].transform(lambda x: pd.qcut(x, 4, labels=False, duplicates="drop"))
    sw["back_q"] = sw.groupby("kind")["back"].transform(lambda x: pd.qcut(x, 4, labels=False, duplicates="drop"))
    out["h3 sweeps by vol quartile"] = sw.groupby(["kind", "vr_q"]).apply(tcl).round(3)
    out["h3 sweeps by depth quartile"] = sw.groupby(["kind", "depth_q"]).apply(tcl).round(3)
    out["h3 sweeps by closeback quartile"] = sw.groupby(["kind", "back_q"]).apply(tcl).round(3)
    out["h3 sweeps by coin"] = sw.groupby(["kind", "coin"]).apply(tcl).round(3)
    out["h3 sweeps by year"] = sw.groupby(["kind", "year"]).apply(tcl).round(3)
    return out
