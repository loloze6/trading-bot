def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            hi = c.rolling(20, min_periods=20).max()
            sd = c.pct_change().rolling(30, min_periods=30).std()
            slip = (hi - c) / hi / sd
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            ret20 = c / c.shift(20) - 1
            for h in [5, 10, 20]:
                fwd = c.shift(-h) / c - 1
                grid = np.zeros(len(b), bool); grid[::h] = True
                df = pd.DataFrame({"coin": coin, "win": w, "h": h, "x": slip, "y": fwd, "rc": rc,
                                   "fx": -b["forecast"].astype(float), "grid": grid,
                                   "ret20": ret20, "ts": pd.to_datetime(b["timestamp"])})
                rows.append(df[df["grid"] & df["y"].notna()])
    A = pd.concat(rows)
    A = A.join(A.groupby(["coin", "h"])["y"].mean().rename("drift"), on=["coin", "h"])
    A["u"] = A["y"] - A["drift"]
    out = {}
    res = []
    for h in [5, 10, 20]:
        s = A[A.rc & (A.h == h) & A.x.notna()].copy()
        lr = stats.linregress(s.x, s.u)
        res.append([h, "raw slip", len(s), lr.slope, lr.slope / lr.stderr])
        s2 = s[s.fx.notna()]
        lr = stats.linregress(s2.fx, s2.u)
        res.append([h, "-forecast (all incl 0)", len(s2), lr.slope, lr.slope / lr.stderr])
        s3 = s2[s2.fx > 0]
        if len(s3) > 5:
            lr = stats.linregress(s3.fx, s3.u)
            res.append([h, "-forecast >0 (plan cases)", len(s3), lr.slope, lr.slope / lr.stderr])
            lr = stats.linregress(s3.x, s3.u)
            res.append([h, "raw slip on plan cases", len(s3), lr.slope, lr.slope / lr.stderr])
        # within window demeaned
        s["xd"] = s.x - s.groupby(["coin", "win"]).x.transform("mean")
        s["ud"] = s.u - s.groupby(["coin", "win"]).u.transform("mean")
        lr = stats.linregress(s.xd, s.ud)
        res.append([h, "raw slip within coin-window", len(s), lr.slope, lr.slope / lr.stderr])
        # year grouping
        s["yr"] = s.ts.dt.year
        s["xy"] = s.x - s.groupby("yr").x.transform("mean")
        s["uy"] = s.u - s.groupby("yr").u.transform("mean")
        lr = stats.linregress(s.xy, s.uy)
        res.append([h, "raw slip within year", len(s), lr.slope, lr.slope / lr.stderr])
    out["slope_compare"] = pd.DataFrame(res, columns=["h", "x", "n", "slope", "t"])
    s = A[A.rc & (A.h == 10) & A.x.notna() & A.fx.notna()].copy()
    out["corr_rawslip_vs_forecast_h10"] = float(np.corrcoef(s.x, s.fx)[0, 1])
    s["xb"] = pd.cut(s.x, [-0.01, 0.01, 1, 2, 3, 5, 50])
    out["h10_by_slip_bin"] = s.groupby("xb", observed=True).agg(n=("u", "size"), mean_u=("u", "mean"),
                                                                 mean_y=("y", "mean"), mean_fx=("fx", "mean"))
    s["yr"] = s.ts.dt.year
    s["deep"] = s.x > s.x.median()
    out["h10_deep_minus_shallow_by_year"] = s.groupby(["yr", "deep"]).u.mean().unstack()
    out["h10_n_by_year"] = s.groupby("yr").size()
    # deep slip with fresh 20d drawdown vs prior 20d return
    s["r20q"] = pd.qcut(s.ret20.rank(method="first"), 3, labels=False)
    out["h10_u_by_ret20_tercile"] = s.groupby("r20q").agg(n=("u", "size"), u=("u", "mean"), x=("x", "mean"))
    lr = stats.linregress(s.ret20.fillna(0), s.u)
    out["h10_slope_u_on_ret20_t"] = float(lr.slope / lr.stderr)
    return out
