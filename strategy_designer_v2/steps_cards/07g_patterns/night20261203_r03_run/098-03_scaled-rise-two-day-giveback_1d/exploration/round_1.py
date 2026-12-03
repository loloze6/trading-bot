def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        # normal drift per horizon: all windows, non-overlapping grid
        drift = {}
        for h in (1, 2, 5):
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    vals.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; op = b["open"]
            r1 = c.pct_change()
            mabs = r1.abs().rolling(30, min_periods=20).mean()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "scaled": r1 / mabs,
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "rng": (hi - lo) / c / mabs,
                "body": (c - op) / c / mabs,
                "r5": (c / c.shift(5) - 1) / (mabs * np.sqrt(5)),
                "r10": (c / c.shift(10) - 1) / (mabs * np.sqrt(10)),
                "r20": (c / c.shift(20) - 1) / (mabs * np.sqrt(20)),
                "dhi20": c / hi.rolling(20).max() - 1,
                "volr": r1.abs().rolling(10).mean() / mabs,
                "vol_rel": b["volume"] / b["volume"].rolling(30, min_periods=20).mean(),
                "up_run": (r1 > 0).astype(int).groupby((r1 <= 0).cumsum()).cumsum(),
            })
            for h in (2, 5):
                fwd = c.shift(-h) / c - 1 - drift[h]
                g = np.zeros(len(c), bool); g[::h] = True
                df[f"x{h}"] = np.where(g, fwd, np.nan)
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    rc = d[(d.trend == "rising") & (d.agit == "calm")]
    out = {"n_rc_grid2": int(rc.x2.notna().sum()), "n_days": int(rc.loc[rc.x2.notna(), "day"].nunique())}

    def clus_t(sub, f, y):
        s = sub[[f, y, "day"]].dropna()
        if len(s) < 30: return (np.nan, np.nan, len(s))
        x = s[f] - s[f].mean(); yy = s[y] - s[y].mean()
        beta = (x * yy).sum() / (x * x).sum()
        e = yy - beta * x
        sc = (x * e).groupby(s["day"]).sum()
        G = len(sc)
        se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (x * x).sum()
        return (beta, beta / se, len(s))

    feats = ["scaled", "clv", "rng", "body", "r5", "r10", "r20", "dhi20", "volr", "vol_rel", "up_run"]
    res = []
    for f in feats:
        for y in ("x2", "x5"):
            b_, t_, n_ = clus_t(rc, f, y)
            res.append({"feat": f, "y": y, "slope": b_, "t": t_, "n": n_})
    out["slopes_rising_calm"] = pd.DataFrame(res)

    qs = []
    for f in feats:
        s = rc[[f, "x2"]].dropna()
        try:
            q = pd.qcut(s[f].rank(method="first"), 5, labels=False)
        except Exception:
            continue
        g = s.groupby(q)["x2"]
        for k, v in g:
            qs.append({"feat": f, "q": k, "mean_x2_%": 100 * v.mean(),
                       "t": v.mean() / (v.std() / np.sqrt(len(v))), "n": len(v)})
    out["quintiles_x2"] = pd.DataFrame(qs)

    s = rc[["wd", "x2"]].dropna()
    out["weekday_x2"] = s.groupby("wd")["x2"].agg(["mean", "count", lambda v: v.mean() / (v.std() / np.sqrt(len(v)))])
    s5 = rc[["coin", "x2"]].dropna()
    out["coin_x2"] = s5.groupby("coin")["x2"].agg(["mean", "count"])
    out["win_x2"] = rc[["win", "x2"]].dropna().groupby("win")["x2"].agg(["mean", "count"])
    return out
