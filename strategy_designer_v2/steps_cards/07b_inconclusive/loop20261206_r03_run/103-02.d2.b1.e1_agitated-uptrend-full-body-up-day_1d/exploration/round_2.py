def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    drift = {}
    for H in [2, 3, 5]:
        for coin, ws in bars.items():
            rs = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - H, H)
                rs += list(c[idx + H] / c[idx] - 1)
            drift[(coin, H)] = np.mean(rs) if rs else np.nan
    out = {}
    def clslope(d, x, y):
        d = d[[x, y, "day"]].dropna()
        X = np.column_stack([np.ones(len(d)), d[x].values]); Y = d[y].values
        XtX = np.linalg.inv(X.T @ X); b = XtX @ X.T @ Y; e = Y - X @ b
        meat = np.zeros((2, 2))
        for _, g in pd.DataFrame({"e": e, "i": range(len(e)), "day": d["day"].values}).groupby("day"):
            s = (X[g.i.values] * g.e.values[:, None]).sum(0); meat += np.outer(s, s)
        G = d["day"].nunique(); N = len(d)
        V = XtX @ meat @ XtX * G / (G - 1) * (N - 1) / (N - 2)
        return pd.Series({"n": N, "days": G, "slope": b[1], "t": b[1] / np.sqrt(V[1, 1])})
    for H in [2, 3, 5]:
        rows = []
        for coin, ws in bars.items():
            for w, df in ws.items():
                df = df.reset_index(drop=True)
                o, h, l, c = df.open.values, df.high.values, df.low.values, df.close.values
                rng = (h - l) / c
                sw = pd.Series(rng).rolling(60, min_periods=20).mean().shift(1).values
                for i in range(0, len(df) - H, H):
                    if not (df.regime_trend.iloc[i] == "rising" and df.regime_agitation.iloc[i] == "agitated"):
                        continue
                    us = max(0, c[i] - o[i]) / (h[i] - l[i]) if h[i] > l[i] else 0
                    rows.append({"coin": coin, "w": int(w[1:]), "day": str(df.timestamp.iloc[i])[:10],
                                 "upshare": us, "relrng": rng[i] / sw[i] if sw[i] > 0 else np.nan,
                                 "u": c[i + H] / c[i] - 1 - drift[(coin, H)]})
        d = pd.DataFrame(rows)
        out[f"H{H}_slope_all"] = clslope(d, "upshare", "u")
        out[f"H{H}_slope_w1-9"] = clslope(d[d.w <= 9], "upshare", "u")
        out[f"H{H}_slope_w10-18"] = clslope(d[d.w >= 10], "upshare", "u")
        d["us_over_rng"] = d.upshare / d.relrng
        out[f"H{H}_slope_upshare_over_relrng"] = clslope(d, "us_over_rng", "u")
        dn = d[d.relrng <= d.relrng.median()]
        out[f"H{H}_slope_narrow_half"] = clslope(dn, "upshare", "u")
        dw = d[d.relrng > d.relrng.median()]
        out[f"H{H}_slope_wide_half"] = clslope(dw, "upshare", "u")
    return out
