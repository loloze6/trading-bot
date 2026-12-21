def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol = r.rolling(20, min_periods=20).std()
            z1 = r / vol
            fwd10 = c.shift(-10) / c - 1
            fwd5 = c.shift(-5) / c - 1
            slide = (c / c.shift(2) - 1) / vol
            ret5 = (c / c.shift(5) - 1) / vol
            df = pd.DataFrame({
                "coin": coin, "win": w, "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "pos": np.arange(len(b)), "z_lag2": z1.shift(2), "z0": z1, "slide": slide, "ret5": ret5,
                "fwd10": fwd10, "fwd5": fwd5, "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"], "vol": vol,
            })
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    # drift per coin: mean of non-overlapping 10-bar returns
    grid = A[A["pos"] % 10 == 0]
    drift = grid.groupby("coin")["fwd10"].mean()
    A["ex10"] = A["fwd10"] - A["coin"].map(drift)
    g5 = A[A["pos"] % 5 == 0].groupby("coin")["fwd5"].mean()
    A["ex5"] = A["fwd5"] - A["coin"].map(g5)
    A["wd"] = A["day"].dt.weekday
    A["year"] = A["day"].dt.year

    def summ(d, col="ex10"):
        d = d.dropna(subset=[col])
        if len(d) < 3:
            return pd.Series({"n": len(d)})
        dd = d.groupby("day")[col].sum()
        nd = len(dd)
        m = d[col].mean()
        t = dd.sum() / (np.sqrt(((dd - dd.mean())**2).sum() * nd / max(nd-1,1))) if nd > 1 else np.nan
        return pd.Series({"n": len(d), "days": nd, "mean": m, "t_day": t, "hit_neg": (d[col] < 0).mean()})

    sharp = A[A["z_lag2"] <= -2].copy()
    out = {}
    out["sharp_by_regime_slide_vs_rebound"] = sharp.assign(
        slid=np.where(sharp["slide"] < 0, "slid", "rebound")).groupby(
        ["trend", "agit", "slid"]).apply(summ)
    calm = sharp[sharp["agit"] == "calm"].copy()
    calm["slide_q"] = pd.qcut(calm["slide"], 4, labels=False, duplicates="drop")
    out["calm_sharp_by_slide_quartile"] = calm.groupby("slide_q").apply(lambda d: pd.concat([summ(d), pd.Series({"slide_mean": d["slide"].mean()})]))
    ag = sharp[sharp["agit"] == "agitated"].copy()
    ag["slide_q"] = pd.qcut(ag["slide"], 4, labels=False, duplicates="drop")
    out["agit_sharp_by_slide_quartile"] = ag.groupby("slide_q").apply(lambda d: pd.concat([summ(d), pd.Series({"slide_mean": d["slide"].mean()})]))
    # slide without sharp fall, calm
    noshp = A[(A["z_lag2"] > -1) & (A["slide"] < -1.5) & (A["agit"] == "calm")]
    out["calm_slide_no_sharp"] = summ(noshp)
    # sharp fall day itself, forward from fall day (z0<=-2), by regime
    out["sharp_fall_day_fwd_by_regime"] = A[A["z0"] <= -2].groupby(["trend", "agit"]).apply(summ)
    out["sharp_rise_day_fwd_by_regime"] = A[A["z0"] >= 2].groupby(["trend", "agit"]).apply(summ)
    # all bars by regime (baseline)
    out["grid_by_regime"] = grid.assign(ex10=grid["fwd10"] - grid["coin"].map(drift)).groupby(["trend", "agit"]).apply(summ)
    # 5-day vol-scaled return quintiles, grid, calm vs agitated
    g = A[A["pos"] % 10 == 0].dropna(subset=["ret5", "ex10"]).copy()
    g["q"] = pd.qcut(g["ret5"], 5, labels=False)
    out["grid_ret5_quintile_by_agit"] = g.groupby(["agit", "q"]).apply(summ)
    out["calm_sharp_slid_by_coin"] = calm[calm["slide"] < 0].groupby("coin").apply(summ)
    out["calm_sharp_slid_by_year"] = calm[calm["slide"] < 0].groupby("year").apply(summ)
    return out
