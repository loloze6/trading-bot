def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values; lo = b["low"].astype(float).values; hi = b["high"].astype(float).values
            n = len(b)
            minlo = pd.Series(lo).rolling(20).min().shift(1).values
            maxhi = pd.Series(hi).rolling(20).max().shift(1).values
            brk = c < minlo
            # bars since previous break
            age = np.full(n, np.nan); last = None
            for i in range(n):
                if not np.isnan(minlo[i]):
                    age[i] = (i - last) if last is not None else np.nan
                if brk[i]: last = i
            depth = (c - minlo) / minlo
            r1 = np.r_[c[1:] / c[:-1] - 1, np.nan]
            ret1d = np.r_[np.nan, c[1:] / c[:-1] - 1]
            rc = (b["regime_trend"].values == "rising") & (b["regime_agitation"].values == "calm")
            for i in range(n):
                d = {"coin": coin, "w": w, "i": i, "rc": rc[i], "brk": bool(brk[i]), "age": age[i],
                     "depth": depth[i], "day_ret": ret1d[i], "rng": (maxhi[i]-c[i])/maxhi[i] if not np.isnan(maxhi[i]) else np.nan,
                     "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i]}
                for h in (1, 2, 3, 5, 10, 20):
                    d[f"f{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    # normal drift per horizon over all bars (non-overlap grid)
    def summ(sub, base, h):
        x = sub[f"f{h}"].dropna() - base
        if len(x) < 3: return (len(x), np.nan, np.nan)
        return (len(x), x.mean(), x.mean()/(x.std(ddof=1)/np.sqrt(len(x))))
    res = []
    for h in (1, 2, 3, 5, 10, 20):
        grid = df[df["i"] % h == 0]
        base = grid[f"f{h}"].dropna().mean()
        rcg = df[df.rc]
        rcbase = rcg[rcg["i"] % h == 0][f"f{h}"].dropna().mean()
        ev = df[df.rc & df.brk]  # every break bar (overlap possible)
        n_, m, t = summ(ev, base, h)
        res.append({"h": h, "drift_all": base, "drift_rc_grid": rcbase, "n_breaks": n_, "brk_mean_minus_drift": m, "t": t,
                    "brk_up_share": (ev[f"f{h}"] > 0).mean()})
    out["breaks_in_rising_calm_by_horizon(long direction)"] = pd.DataFrame(res)
    # same in other regimes for context, h=5
    df["reg"] = df.trend + "_" + df.agit
    ev = df[df.brk]
    base5 = df[df.i % 5 == 0]["f5"].dropna().mean()
    g = ev.groupby("reg")["f5"].agg(["count", "mean", lambda s: (s > 0).mean()])
    out["breaks_f5_by_regime"] = g
    e = df[df.rc & df.brk].copy()
    e["depth_q"] = pd.qcut(e["depth"], 3, labels=["deep", "mid", "shallow"], duplicates="drop")
    out["rc_breaks_by_depth"] = e.groupby("depth_q")[["f1", "f3", "f5", "f10"]].agg(["count", "mean"])
    e["age_q"] = pd.qcut(e["age"].rank(method="first"), 3, labels=["short", "mid", "long"])
    out["rc_breaks_by_age"] = e.groupby("age_q")[["age", "f3", "f5", "f10"]].mean()
    e["dr_q"] = pd.qcut(e["day_ret"].rank(method="first"), 3, labels=["bigdrop", "mid", "smalldrop"])
    out["rc_breaks_by_dayret"] = e.groupby("dr_q")[["day_ret", "f1", "f3", "f5", "f10"]].mean()
    out["rc_breaks_by_coin"] = e.groupby("coin")[["f5", "f10"]].agg(["count", "mean"])
    out["rc_breaks_by_window"] = e.groupby("w")[["f5"]].agg(["count", "mean"])
    # first break vs repeated (break within prior 5 bars)
    e["first"] = e["age"] > 5
    out["rc_first_vs_repeat"] = e.groupby("first")[["f1", "f3", "f5", "f10"]].agg(["count", "mean"])
    # rc non-break days, f5 by day return tercile (long dir)
    nb = df[df.rc & ~df.brk & (df.i % 5 == 0)]
    out["rc_nonbreak_grid_f5_mean"] = nb["f5"].mean()
    out["rc_all_grid_f5_mean"] = df[df.rc & (df.i % 5 == 0)]["f5"].mean()
    return out
