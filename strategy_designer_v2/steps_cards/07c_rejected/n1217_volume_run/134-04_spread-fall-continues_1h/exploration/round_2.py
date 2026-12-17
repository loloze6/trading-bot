def explore(data):
    import numpy as np, pandas as pd
    from numpy.lib.stride_tricks import sliding_window_view as swv
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].values.astype(float); v = b["volume"].values.astype(float)
            n = len(c)
            if n < 200: continue
            ret24 = np.full(n, np.nan); ret24[24:] = c[24:] / c[:-24] - 1
            top3 = np.full(n, np.nan)
            sw = swv(v, 24); srt = np.sort(sw, axis=1); tot = sw.sum(1)
            with np.errstate(all="ignore"):
                top3[23:] = srt[:, -3:].sum(1) / tot
            sd24 = pd.Series(ret24).rolling(720, min_periods=240).std().values
            ts = pd.to_datetime(b["timestamp"])
            for h in [24, 48, 72, 96]:
                idx = np.arange(0, n - h, h)
                fwd = c[idx + h] / c[idx] - 1
                rows.append(pd.DataFrame({"coin": coin, "w": w, "h": h, "fwd": fwd,
                    "z": ret24[idx] / sd24[idx], "top3": top3[idx],
                    "day": ts.iloc[idx].dt.floor("D").values, "year": ts.iloc[idx].dt.year.values,
                    "wnum": int(w[1:]),
                    "trend": b["regime_trend"].values[idx], "agit": b["regime_agitation"].values[idx]}))
    d = pd.concat(rows, ignore_index=True)
    d["drift"] = d.groupby(["coin", "h"])["fwd"].transform("mean")
    d["sdh"] = d.groupby(["coin", "h"])["fwd"].transform("std")
    d["un"] = d["fwd"] - d["drift"]
    d = d.dropna(subset=["z", "top3", "un"])
    d["even_pct"] = 1 - d.groupby(["coin", "h"])["top3"].rank(pct=True)
    def st(g):
        x = g["un"]; m = x.mean()
        ds = (x - m).groupby(g["day"]).sum()
        t = x.sum() / np.sqrt((ds ** 2).sum()) if len(ds) > 1 else np.nan
        return pd.Series({"n": len(x), "days": g["day"].nunique(), "mean_un%": 100 * m,
                          "strength": (g["un"] / g["sdh"]).mean(), "t_day": t})
    out = {}
    f = d[d.z < 0].copy()
    f["zQ"] = f.groupby("h")["z"].transform(lambda s: pd.qcut(-s, 3, labels=False))
    f["eT"] = pd.cut(f.even_pct, [0, 1/3, 2/3, 1], labels=["burst", "mid", "even"], include_lowest=True)
    # long-signed: positive = rebound
    out["falls: horizon x size tercile x evenness"] = f[f.zQ == 2].groupby(["h", "eT"]).apply(st)
    big = f[(f.zQ == 2) & (f.h == 48)]
    out["h48 large falls, even third, by window half"] = big[big.eT == "even"].groupby(np.where(big[big.eT == "even"].wnum <= 14, "w1-14", "w15-18")).apply(st)
    out["h48 large falls even third by trend"] = big[big.eT == "even"].groupby("trend").apply(st)
    out["h48 large falls even third by agit"] = big[big.eT == "even"].groupby("agit").apply(st)
    out["h48 large falls even third by coin"] = big[big.eT == "even"].groupby("coin").apply(st)
    out["h48 large falls burst third by trend"] = big[big.eT == "burst"].groupby("trend").apply(st)
    # graded score: -z * even_pct over all falls at h48, by quintile
    g = f[f.h == 48].copy()
    g["score"] = (-g.z) * g.even_pct
    g["sQ"] = pd.qcut(g.score, 5, labels=False)
    out["h48 all falls by quintile of (fall size x evenness)"] = g.groupby("sQ").apply(st)
    g["sQb"] = pd.qcut((-g.z) * (1 - g.even_pct), 5, labels=False)
    out["h48 all falls by quintile of (fall size x burstiness)"] = g.groupby("sQb").apply(st)
    # mirror on rises (long-signed; negative = reversal)
    r = d[(d.z > 0) & (d.h == 48)].copy()
    r["score"] = r.z * r.even_pct
    r["sQ"] = pd.qcut(r.score, 5, labels=False)
    out["h48 all rises by quintile of (rise size x evenness)"] = r.groupby("sQ").apply(st)
    return out
