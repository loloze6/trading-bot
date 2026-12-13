def explore(data):
    import pandas as pd, numpy as np
    rec = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            c = b["close"].astype(float).values
            up = pd.Series(np.r_[np.nan, (np.diff(c) > 0).astype(float)])
            share_up = up.rolling(20).mean()
            ret20 = pd.Series(c) / pd.Series(c).shift(20) - 1
            lh = pd.to_numeric(b["debug_info.components.down_share.last_history_value"], errors="coerce").values
            pp = pd.to_numeric(b["debug_info.components.down_share.post_pipeline_value"], errors="coerce").values
            fall = (b["regime_trend"] == "falling").values
            n = len(b)
            fwd = np.full(n, np.nan)
            fwd[:-10] = c[10:] / c[:-10] - 1
            ongrid = np.zeros(n, bool); ongrid[::10] = True
            for i in range(n):
                rec.append({"coin": coin, "w": w, "fall": fall[i], "grid": ongrid[i],
                            "share_up": share_up.iloc[i], "ret20": ret20.iloc[i],
                            "lh": lh[i], "pp": pp[i], "fwd10": fwd[i]})
    d = pd.DataFrame(rec)
    f = d[d.fall & d.lh.notna()].copy()
    out = {}
    out["lh_vs_ret20_sign"] = f.groupby(f.ret20 > 0)["lh"].describe()
    out["lh_zero_share_by_ret20_sign"] = f.groupby(f.ret20 > 0)["lh"].apply(lambda s: float((s == 0).mean()))
    out["corr_lh"] = pd.Series({"lh~share_up": float(f[["lh","share_up"]].corr().iloc[0,1]),
                                "lh~ret20": float(f[["lh","ret20"]].corr().iloc[0,1])})
    out["lh_distinct_values"] = float(f.lh.nunique())
    out["pp_nonzero_count"] = float((f.pp != 0).sum())
    # how often the situation (down-day share above half) occurs on the falling grid, by coin and year
    g = d[d.fall & d.grid & d.fwd10.notna() & d.share_up.notna()].copy()
    g["down_major"] = g.share_up < 0.5
    out["grid_falling_by_coin"] = g.groupby("coin").agg(cases=("down_major","size"), down_major=("down_major","sum"))
    out["grid_falling_by_window"] = g.groupby("w").agg(cases=("down_major","size"), down_major=("down_major","sum"))
    # rough slope of excess on down-day share in falling grid (indicative only)
    mean10 = d[d.grid & d.fwd10.notna()].groupby("coin")["fwd10"].mean()
    g["excess"] = g.fwd10 - g.coin.map(mean10)
    g["dshare"] = np.clip(0.5 - g.share_up, 0, None)
    x = g.dshare; y = g.excess
    slope = np.cov(x, y)[0,1] / x.var()
    res = y - (y.mean() + slope*(x - x.mean()))
    se = np.sqrt((res**2).sum()/(len(x)-2) / ((x - x.mean())**2).sum())
    out["indicative_slope"] = pd.Series({"n": len(g), "slope_excess_on_downshare": float(slope), "t": float(slope/se),
                                         "excess_mean_down_major": float(g.loc[g.down_major,"excess"].mean()),
                                         "excess_sd_down_major": float(g.loc[g.down_major,"excess"].std())})
    return out
