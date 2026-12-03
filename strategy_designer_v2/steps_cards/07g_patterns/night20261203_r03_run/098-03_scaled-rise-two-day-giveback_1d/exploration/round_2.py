def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        drift = {}
        for h in (1, 2, 3, 5):
            vals = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    vals.append(c[i + h] / c[i] - 1)
            drift[h] = np.mean(vals) if vals else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]
            r1 = c.pct_change()
            mabs = r1.abs().rolling(30, min_periods=20).mean()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "scaled": r1 / mabs, "r1": r1,
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "rng": (hi - lo) / c / mabs,
            })
            for h in (1, 2, 3, 5):
                fwd = c.shift(-h) / c - 1
                g = np.zeros(len(c), bool); g[::h] = True
                df[f"x{h}"] = np.where(g, fwd - drift[h], np.nan)
                df[f"t{h}"] = np.where(g, fwd, np.nan)
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    rc = d[(d.trend == "rising") & (d.agit == "calm")].copy()

    def clus_t(sub, f, y):
        s = sub[[f, y, "day"]].dropna()
        if len(s) < 20: return (np.nan, np.nan, len(s), 0)
        x = s[f] - s[f].mean(); yy = s[y] - s[y].mean()
        beta = (x * yy).sum() / (x * x).sum()
        e = yy - beta * x
        sc = (x * e).groupby(s["day"]).sum(); G = len(sc)
        se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (x * x).sum()
        return (beta, beta / se, len(s), G)

    out = {}
    r = []
    for y in ("x1", "x2", "x3", "x5", "t2"):
        b_, t_, n_, g_ = clus_t(rc, "clv", y)
        r.append({"y": y, "slope": b_, "t": t_, "n": n_, "days": g_})
    out["clv_by_horizon"] = pd.DataFrame(r)
    r = []
    for name, sub in [("up_days", rc[rc.r1 > 0]), ("down_days", rc[rc.r1 <= 0]),
                      ("clv_upper_half", rc[rc.clv >= 0.5]), ("clv_lower_half", rc[rc.clv < 0.5]),
                      ("up_and_upper", rc[(rc.r1 > 0) & (rc.clv >= 0.5)])]:
        b_, t_, n_, g_ = clus_t(sub, "clv", "x2")
        r.append({"sub": name, "slope": b_, "t": t_, "n": n_, "days": g_})
    rc["clv_x_sc"] = rc.clv * rc.scaled.clip(lower=0)
    b_, t_, n_, g_ = clus_t(rc, "clv_x_sc", "x2")
    r.append({"sub": "clv*pos_scaled", "slope": b_, "t": t_, "n": n_, "days": g_})
    rc["clv_x_rng"] = (rc.clv - 0.5) * rc.rng
    b_, t_, n_, g_ = clus_t(rc, "clv_x_rng", "x2")
    r.append({"sub": "(clv-.5)*rng", "slope": b_, "t": t_, "n": n_, "days": g_})
    out["clv_subsets"] = pd.DataFrame(r)
    r = []
    for k, sub in rc.groupby("coin"):
        b_, t_, n_, g_ = clus_t(sub, "clv", "x2"); r.append({"coin": k, "slope": b_, "t": t_, "n": n_})
    out["clv_by_coin"] = pd.DataFrame(r)
    r = []
    for k, sub in rc.groupby("win"):
        s = sub[["clv", "x2"]].dropna()
        if len(s) >= 10:
            r.append({"win": k, "corr": s.clv.corr(s.x2), "n": len(s)})
    out["clv_by_window"] = pd.DataFrame(r)
    s = rc[["clv", "x2", "t2"]].dropna()
    q = pd.qcut(s.clv.rank(method="first"), 5, labels=False)
    out["clv_quint"] = s.groupby(q).agg(x2=("x2", "mean"), t2=("t2", "mean"), n=("x2", "count"))
    # every regime, for contrast
    r = []
    for (tr, ag), sub in d.groupby(["trend", "agit"]):
        b_, t_, n_, g_ = clus_t(sub, "clv", "x2"); r.append({"trend": tr, "agit": ag, "slope": b_, "t": t_, "n": n_})
    out["clv_by_regime"] = pd.DataFrame(r)
    return out
