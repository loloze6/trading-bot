def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    H = [1, 3, 6, 12]
    rows = []
    drift = {}; usual = {}
    for c in bars:
        for h in H:
            rs = []
            for w, b in bars[c].items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rs.append(cl[idx + h] / cl[idx] - 1)
            r = np.concatenate(rs) if rs else np.array([])
            drift[(c, h)] = np.nanmean(r); usual[(c, h)] = np.nanstd(r)
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            hi = b["high"].astype(float); lo = b["low"].astype(float); cl = b["close"].astype(float)
            vol = b["volume"].astype(float)
            ph = hi.shift(1).rolling(6).max()
            vr = vol / vol.shift(1).rolling(30).mean()
            atr = (hi - lo).shift(1).rolling(30).mean()
            brk = (cl > ph)
            sweep = (hi > ph) & (cl <= ph)
            depth = (cl - ph) / atr
            pierce = (hi - ph) / atr
            reclaim = (ph - cl) / atr
            d = pd.to_datetime(b["timestamp"]).dt.floor("D")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            n = len(b)
            for h in H:
                fwd = cl.shift(-h) / cl - 1
                cell = np.arange(n) // h
                for kind, m in (("brk", brk), ("sweep", sweep)):
                    sel = m & fwd.notna() & ph.notna()
                    df = pd.DataFrame({"cell": cell[sel.values], "i": np.where(sel.values)[0]})
                    first = df.groupby("cell")["i"].min().values
                    for i in first:
                        rows.append((c, w, h, kind, yr[i], d[i], fwd[i] - drift[(c, h)], fwd[i], fwd[i] / usual[(c, h)] if usual[(c,h)] > 0 else np.nan,
                                     vr[i], depth[i], pierce[i], reclaim[i], b["regime_trend"][i], b["regime_agitation"][i]))
    R = pd.DataFrame(rows, columns=["coin", "w", "h", "kind", "yr", "day", "um", "tm", "str", "vr", "depth", "pierce", "reclaim", "trend", "agit"])

    def tpool(g):
        s = g.groupby("day")["um"].sum(); nday = len(s); m = g["um"].mean()
        dev = g.assign(dv=g["um"] - m).groupby("day")["dv"].sum()
        G = nday
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / len(g) if G > 1 else np.nan
        return pd.Series({"n": len(g), "days": nday, "um_bp": m * 1e4, "tm_bp": g["tm"].mean() * 1e4, "str": g["str"].mean(), "t": m / se if se else np.nan})

    out = {}
    out["by_kind_h"] = R.groupby(["kind", "h"]).apply(tpool)
    B3 = R[(R.kind == "brk") & (R.h == 3)].copy()
    B3["vq"] = pd.qcut(B3["vr"], 5, labels=False, duplicates="drop")
    B3["dq"] = pd.qcut(B3["depth"], 5, labels=False, duplicates="drop")
    out["brk3_by_volq"] = B3.groupby("vq").apply(tpool)
    out["brk3_by_depthq"] = B3.groupby("dq").apply(tpool)
    out["brk3_by_coin"] = B3.groupby("coin").apply(tpool)
    out["brk3_by_window"] = B3.groupby("w").apply(tpool)
    out["brk3_by_regime"] = B3.groupby(["trend", "agit"]).apply(tpool)
    S3 = R[(R.kind == "sweep") & (R.h == 3)].copy()
    S3["pq"] = pd.qcut(S3["pierce"], 4, labels=False, duplicates="drop")
    S3["vq"] = pd.qcut(S3["vr"], 4, labels=False, duplicates="drop")
    out["sweep3_by_pierceq"] = S3.groupby("pq").apply(tpool)
    out["sweep3_by_volq"] = S3.groupby("vq").apply(tpool)
    out["sweep3_by_regime"] = S3.groupby(["trend", "agit"]).apply(tpool)
    B12 = R[(R.kind == "brk") & (R.h == 12)].copy()
    out["brk12_by_regime"] = B12.groupby(["trend", "agit"]).apply(tpool)
    return out
