def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    H = [1, 3, 5, 10, 20]
    drift = {}
    for coin, wins in data["bars"].items():
        # normal drift per horizon: non-overlapping grid of all windows
        for h in H:
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rs.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sd = r.rolling(30).std().shift(1)
            z = r / sd
            z_cur = r / r.rolling(30).std()
            n = len(b)
            for i in range(n):
                rec = {"coin": coin, "w": w, "i": i, "z": z_cur.iloc[i],
                       "fc": b["forecast"].iloc[i],
                       "rc": (b["regime_trend"].iloc[i] == "rising") and (b["regime_agitation"].iloc[i] == "calm"),
                       "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                       "year": pd.Timestamp(b["timestamp"].iloc[i]).year}
                for h in H:
                    rec[f"f{h}"] = (c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]) if i + h < n else np.nan
                    rec[f"g{h}"] = (i % h == 0)
                rows.append(rec)
    df = pd.DataFrame(rows)

    def slope(d, h):
        d = d.dropna(subset=["z", f"f{h}"])
        if len(d) < 10:
            return (np.nan, np.nan, len(d))
        s = stats.linregress(d["z"], d[f"f{h}"])
        return (s.slope, s.slope / s.stderr, len(d))

    rc = df[df.rc]
    t = []
    for h in H:
        g = rc[rc[f"g{h}"]]
        s_all = slope(g, h)
        s_up = slope(g[g.z > 0], h)
        s_dn = slope(g[g.z <= 0], h)
        t.append({"h": h, "slope_all": s_all[0], "t_all": s_all[1], "n": s_all[2],
                  "t_up_only": s_up[1], "n_up": s_up[2], "t_down_only": s_dn[1]})
    out["rising_calm_slope_by_horizon"] = pd.DataFrame(t)

    # other regimes, h=10, for comparison
    t = []
    for (tr, ag), g in df[df.g10].groupby(["trend", "agit"]):
        s = slope(g, 10)
        t.append({"trend": tr, "agit": ag, "slope": s[0], "t": s[1], "n": s[2]})
    out["h10_slope_by_regime"] = pd.DataFrame(t)

    # buckets of z in rising calm, h=10 and h=5 grid
    for h in [5, 10]:
        g = rc[rc[f"g{h}"]].dropna(subset=["z", f"f{h}"]).copy()
        g["bucket"] = pd.cut(g.z, [-10, -1.5, -0.5, 0, 0.5, 1, 1.5, 2, 10])
        out[f"rc_buckets_h{h}"] = g.groupby("bucket", observed=True)[f"f{h}"].agg(["count", "mean", "median"])
    # by coin and by year, h=10
    g = rc[rc.g10]
    out["rc_h10_by_coin"] = pd.DataFrame({c: dict(zip(["slope", "t", "n"], slope(d, 10))) for c, d in g.groupby("coin")}).T
    out["rc_h10_by_year"] = pd.DataFrame({y: dict(zip(["slope", "t", "n"], slope(d, 10))) for y, d in g.groupby("year")}).T
    # all bars (overlapping) t for info, h=10 up days
    gg = rc[rc.z > 0].dropna(subset=["f10"])
    out["rc_up_days_overlapping_mean_f10"] = float(gg.f10.mean())
    out["rc_bars"] = int(len(rc))
    return out
