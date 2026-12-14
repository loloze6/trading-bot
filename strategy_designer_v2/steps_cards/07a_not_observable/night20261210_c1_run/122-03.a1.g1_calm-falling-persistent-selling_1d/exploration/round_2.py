def explore(data):
    import pandas as pd, numpy as np
    out = {}
    rows = []
    allb = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            fc = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            c = b["close"].astype(float)
            up = (c.diff() > 0).astype(float)
            upshare = up.rolling(20, min_periods=20).mean() - 0.5
            z = (upshare - upshare.rolling(60, min_periods=20).mean()) / upshare.rolling(60, min_periods=20).std()
            would = fc & (z < 0)
            grid = (np.arange(len(b)) % 10 == 0) & (np.arange(len(b)) + 10 < len(b))
            fwd = c.shift(-10) / c - 1
            rows.append({"coin": coin, "win": w, "year": int(pd.to_datetime(b["timestamp"].iloc[0]).year),
                         "bars": len(b), "fallcalm": int(fc.sum()),
                         "fc_nonzero_fcst": int(((b["forecast"] != 0) & fc).sum()),
                         "any_nonzero_fcst": int((b["forecast"].fillna(0) != 0).sum()),
                         "alloc_nonzero": int((b["postRebalance_current_allocation"].abs() > 1e-9).sum()),
                         "fc_grid": int((fc & grid).sum()),
                         "would_cases_grid": int((would & grid).sum()),
                         "raw_neg_fc_grid": int((fc & grid & (upshare < 0)).sum())})
            tmp = b[["regime_trend", "regime_agitation", "regime", "forecast"]].copy()
            tmp["upshare"] = upshare; tmp["z"] = z; tmp["fwd"] = fwd; tmp["grid"] = grid; tmp["coin"] = coin
            allb.append(tmp)
    df = pd.DataFrame(rows)
    out["per coin"] = df.groupby("coin")[["bars", "fallcalm", "fc_grid", "would_cases_grid", "raw_neg_fc_grid", "fc_nonzero_fcst", "any_nonzero_fcst", "alloc_nonzero"]].sum()
    out["per year"] = df.groupby("year")[["bars", "fallcalm", "fc_grid", "would_cases_grid"]].sum()
    A = pd.concat(allb)
    A["tr_ag"] = A["regime_trend"] + "_" + A["regime_agitation"]
    out["tr_ag x detector slot"] = pd.crosstab(A["tr_ag"], A["regime"])
    out["forecast by tr_ag"] = A.groupby("tr_ag")["forecast"].agg(lambda s: (s.fillna(0) != 0).mean())
    g = A[A["grid"] & (A["tr_ag"] == "falling_calm") & (A["z"] < 0)].dropna(subset=["fwd"])
    out["would cases fwd"] = pd.Series({"n": len(g), "mean_fwd": g["fwd"].mean(), "sd_fwd": g["fwd"].std(),
                                       "corr_absz_fwd": g["z"].abs().corr(g["fwd"])})
    out["z spread in falling calm"] = A.loc[A["tr_ag"] == "falling_calm", "z"].describe()
    return out
