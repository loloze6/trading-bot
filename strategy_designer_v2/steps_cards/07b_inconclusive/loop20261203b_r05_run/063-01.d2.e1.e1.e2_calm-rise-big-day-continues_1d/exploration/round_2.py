def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    H = [3, 5, 7, 10]
    drift = {}
    for coin, wins in data["bars"].items():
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
            z = r / r.rolling(30).std()
            fc = b["forecast"]
            n = len(b)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            for i in range(n):
                if not rc.iloc[i]:
                    continue
                rec = {"coin": coin, "w": w, "i": i, "z": z.iloc[i], "fc": fc.iloc[i],
                       "year": pd.Timestamp(b["timestamp"].iloc[i]).year}
                for h in H:
                    rec[f"f{h}"] = (c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]) if i + h < n else np.nan
                rows.append(rec)
    df = pd.DataFrame(rows)

    def sl(d, x, y):
        d = d.dropna(subset=[x, y])
        if len(d) < 8 or d[x].std() == 0:
            return (np.nan, np.nan, len(d))
        s = stats.linregress(d[x], d[y])
        return (s.slope, s.slope / s.stderr, len(d))

    # slope on forecast (plan's measure) vs on z, every grid offset
    t = []
    for h in H:
        for off in range(h):
            g = df[(df.i % h) == off]
            a = sl(g, "fc", f"f{h}")
            b_ = sl(g, "z", f"f{h}")
            u = g[g.z > 0]
            c_ = sl(u, "z", f"f{h}")
            t.append({"h": h, "off": off, "t_fc": a[1], "t_z": b_[1], "t_z_up": c_[1], "n": a[2], "n_up": c_[2]})
    tt = pd.DataFrame(t)
    out["offsets_summary"] = tt.groupby("h")[["t_fc", "t_z", "t_z_up", "n", "n_up"]].agg(["mean", "min", "max"]).round(2)

    # up days: mean unusual move by z tercile among up days, per h (overlapping, info) and grid-0
    for h in [5, 10]:
        u = df[(df.z > 0)].dropna(subset=[f"f{h}"]).copy()
        u["q"] = pd.cut(u.z, [0, 0.5, 1, 1.5, 10])
        out[f"up_days_all_bars_h{h}"] = u.groupby("q", observed=True)[f"f{h}"].agg(["count", "mean"]).round(4)

    # by year and coin, h5 grid0, up days slope on z
    g = df[(df.i % 5) == 0]
    out["h5_by_year"] = pd.DataFrame({y: dict(zip(["slope", "t", "n"], sl(d, "z", "f5"))) for y, d in g.groupby("year")}).T
    out["h5_by_coin"] = pd.DataFrame({y: dict(zip(["slope", "t", "n"], sl(d, "z", "f5"))) for y, d in g.groupby("coin")}).T
    # by window, h5: mean f5 of z>1 days vs others (all bars, info)
    df["big"] = df.z > 1
    out["big_day_vs_rest_h5_by_year"] = df.dropna(subset=["f5"]).groupby(["year", "big"])["f5"].agg(["count", "mean"]).round(4)
    out["share_fc_pos"] = float((df.fc > 0).mean())
    out["corr_fc_z"] = float(df[["fc", "z"]].corr().iloc[0, 1])
    return out
