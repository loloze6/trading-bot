def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # drift per horizon over all windows (non-overlapping)
        drifts = {}
        for h in (3, 6, 12):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs.extend(c[idx + h] / c[idx] - 1)
            drifts[h] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; hi = b["high"]; lo = b["low"]; v = b["volume"]
            prevhi = hi.shift(1).rolling(6).max()
            prevlo = lo.shift(1).rolling(6).min()
            vm = v.shift(1).rolling(30).mean()
            lv = np.log(v / vm)
            # past 5-day (30 bar) return for context
            r30 = c / c.shift(30) - 1
            # bar's own return and close location
            rng = (hi - lo).replace(0, np.nan)
            clv = (c - lo) / rng
            n = len(b)
            df = pd.DataFrame({
                "coin": coin, "window": w, "pos": np.arange(n),
                "up": c > prevhi, "dn": c < prevlo,
                "lv": lv, "depth": (c / prevhi - 1), "ddepth": (prevlo / c - 1),
                "r30": r30, "clv": clv,
                "hour": pd.to_datetime(b["timestamp"]).dt.hour,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            for h in (3, 6, 12):
                fr = c.shift(-h) / c - 1
                df[f"x{h}"] = fr - drifts[h]
                df[f"g{h}"] = (df["pos"] % h == 0)
            rows.append(df)
    A = pd.concat(rows, ignore_index=True).dropna(subset=["lv"])
    out = {}

    def summ(d, col, by):
        g = d.groupby(by, observed=True)[col]
        r = g.agg(["count", "mean", "std"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["count"]))
        r["mean_%"] = r["mean"] * 100
        return r[["count", "mean_%", "t"]].round(3)

    U = A[A.up]
    for h in (3, 6, 12):
        d = U[U[f"g{h}"]].dropna(subset=[f"x{h}"]).copy()
        d["lvq"] = pd.qcut(d["lv"], 5, labels=False)
        out[f"up break: excess {h}bars by vol quintile"] = summ(d, f"x{h}", "lvq")
    d = U[U["g6"]].dropna(subset=["x6"]).copy()
    d["lvq"] = pd.qcut(d["lv"], 3, labels=["light", "mid", "heavy"])
    d["reg"] = d["trend"].astype(str) + " " + d["agit"].astype(str)
    out["up break heavy third x6 by regime"] = summ(d[d.lvq == "heavy"], "x6", "reg")
    out["up break light third x6 by regime"] = summ(d[d.lvq == "light"], "x6", "reg")
    d["dq"] = pd.qcut(d["depth"], 3, labels=["shallow", "mid", "deep"])
    out["up break x6 by depth x vol"] = summ(d, "x6", ["dq", "lvq"])
    out["up break x6 by hour"] = summ(d, "x6", "hour")
    # breakdowns (mirror) for context
    D = A[A.dn]
    d2 = D[D["g6"]].dropna(subset=["x6"]).copy()
    d2["lvq"] = pd.qcut(d2["lv"], 5, labels=False)
    out["down break: excess 6bars by vol quintile"] = summ(d2, "x6", "lvq")
    d2["reg"] = d2["trend"].astype(str) + " " + d2["agit"].astype(str)
    d2["lv3"] = pd.qcut(d2["lv"], 3, labels=["light", "mid", "heavy"])
    out["down break heavy third x6 by regime"] = summ(d2[d2.lv3 == "heavy"], "x6", "reg")
    # all bars: x6 by volume quintile (non-breakout)
    N = A[(~A.up) & (~A.dn) & A["g6"]].dropna(subset=["x6"]).copy()
    N["lvq"] = pd.qcut(N["lv"], 5, labels=False)
    out["no break bars x6 by vol quintile"] = summ(N, "x6", "lvq")
    return out
