def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 2, 3, 5, 10, 20]
    bars = data["bars"]
    # drift per coin per h (non-overlapping grid, all windows)
    drift = {}
    sd = {}
    for c, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                rs.extend(cl[idx + h] / cl[idx] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
            sd[(c, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            lo = b["low"].values; cl = b["close"].values
            n = len(b)
            floor = pd.Series(lo).shift(1).rolling(20).min().values
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            ts = pd.to_datetime(b["timestamp"])
            for t in range(n):
                if not rc[t] or np.isnan(floor[t]):
                    continue
                brk = cl[t] < floor[t]
                # touches held
                f = floor[t]
                seg_lo = lo[t-20:t]; seg_cl = cl[t-20:t]
                touches = int(np.sum((seg_lo <= f * 1.01) & (seg_cl > f)))
                prevbrk = False
                if t >= 1 and not np.isnan(floor[t-1]):
                    prevbrk = cl[t-1] < floor[t-1]
                r20 = cl[t] / cl[t-20] - 1
                d = {"coin": c, "win": w, "t": t, "year": ts.iloc[t].year, "brk": brk,
                     "touches": touches, "depth": cl[t] / f - 1, "fresh": brk and not prevbrk,
                     "r20": r20, "dayret": cl[t] / cl[t-1] - 1,
                     "pos": float(b["postRebalance_current_allocation"].iloc[t]),
                     "day": ts.iloc[t].normalize()}
                for h in H:
                    if t + h < n:
                        d[f"r{h}"] = cl[t+h] / cl[t] - 1
                        d[f"u{h}"] = -(d[f"r{h}"] - drift[(c, h)])  # short-signed unusual
                        d[f"z{h}"] = d[f"u{h}"] / sd[(c, h)]
                if t + 5 < n:
                    d["recover5"] = bool(np.any(cl[t+1:t+6] > f))
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    out["n_rising_calm_days_and_breaks"] = pd.Series({"rc_days": len(df), "breaks": int(df.brk.sum()),
                                                      "fresh_breaks": int(df.fresh.sum())})
    def tday(sub, col):
        s = sub.dropna(subset=[col])
        if len(s) < 3: return (len(s), np.nan, np.nan, 0)
        g = s.groupby("day")[col].sum()
        m = s[col].mean()
        se = np.sqrt((( s.groupby("day")[col].apply(lambda x: (x - m).sum()) )**2).sum()) / len(s)
        return (len(s), m, m / se if se > 0 else np.nan, s.day.nunique())
    def grid(sub_mask, h):
        # first event per grid cell of h within window
        s = df[sub_mask].copy()
        s["cell"] = s.t // h
        return s.sort_values("t").groupby(["coin", "win", "cell"]).head(1)
    res = []
    for h in H:
        for name, m in [("break", df.brk), ("fresh_break", df.fresh), ("no_break", ~df.brk), ("all_rc", df.brk | ~df.brk)]:
            g = grid(m, h)
            n, mu, t, nd = tday(g, f"u{h}")
            res.append({"h": h, "group": name, "n": n, "days": nd, "mean_short_unusual": mu, "t": t,
                        "mean_z": g[f"z{h}"].mean()})
    out["by_horizon_group"] = pd.DataFrame(res)
    # breaks: by touches tercile, depth, coin, year (h=5 grid and fresh)
    g5 = grid(df.brk, 5)
    g5["touch_bin"] = pd.cut(g5.touches, [-1, 0, 1, 2, 20])
    out["brk_h5_by_touches"] = g5.groupby("touch_bin")[["u1", "u5", "u10"]].agg(["mean", "count"])
    g5["depth_bin"] = pd.qcut(g5.depth, 3, duplicates="drop")
    out["brk_h5_by_depth"] = g5.groupby("depth_bin")[["u1", "u5", "u10"]].agg(["mean", "count"])
    g5["r20_bin"] = pd.qcut(g5.r20, 3, duplicates="drop")
    out["brk_h5_by_r20"] = g5.groupby("r20_bin")[["u1", "u5", "u10"]].agg(["mean", "count"])
    out["brk_h5_by_coin"] = g5.groupby("coin")[["u5", "u10"]].agg(["mean", "count"])
    out["brk_h5_by_year"] = g5.groupby("year")[["u5", "u10"]].agg(["mean", "count"])
    out["brk_recover_share_5d"] = g5["recover5"].mean()
    out["brk_h5_by_recover"] = g5.groupby("recover5")[["u5", "u10"]].agg(["mean", "count"])
    out["brk_h5_by_fresh"] = g5.groupby("fresh")[["u1", "u5", "u10"]].agg(["mean", "count"])
    # dayret size of breaking day
    g5["dr_bin"] = pd.qcut(g5.dayret, 3, duplicates="drop")
    out["brk_h5_by_dayret"] = g5.groupby("dr_bin")[["u1", "u5", "u10"]].agg(["mean", "count"])
    # correlation of depth with u5 (graded)
    s = g5.dropna(subset=["u5"])
    out["corr_brk_u5"] = pd.Series({"depth": stats.spearmanr(s.depth, s.u5)[0],
                                    "touches": stats.spearmanr(s.touches, s.u5)[0],
                                    "r20": stats.spearmanr(s.r20, s.u5)[0],
                                    "dayret": stats.spearmanr(s.dayret, s.u5)[0], "n": len(s)})
    return out
