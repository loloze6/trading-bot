def explore(data):
    import pandas as pd, numpy as np
    out = {}
    bars = data["bars"]
    ys = []
    for c, ws in bars.items():
        for w, df in ws.items():
            s = df[["timestamp", "us_2y_yield"]].copy()
            ys.append(s)
    y = pd.concat(ys).dropna()
    y["timestamp"] = pd.to_datetime(y["timestamp"])
    y = y.groupby("timestamp")["us_2y_yield"].first().sort_index().asfreq("D").ffill()
    ch = y.diff(20)
    # plan's wording: change / prior-365 mean abs change, x10
    mabs = ch.abs().shift(1).rolling(365, min_periods=91).mean()
    z_plan = ch / mabs * 10
    # a plain standardise (z-score, no x10) as the engine's transform may compute it
    mu = ch.rolling(365, min_periods=91).mean(); sd = ch.rolling(365, min_periods=91).std()
    z_raw = ((ch - mu) / sd)
    out["z_raw_max_and_share_ge2"] = pd.Series({"z_raw_max": z_raw.max(), "z_raw_ge2_days": int((z_raw >= 2).sum()),
                                               "z_raw_ge20_days": int((z_raw >= 20).sum()),
                                               "z_plan_ge20_days": int((z_plan >= 20).sum())})
    # joint situation by plan definition: cases per coin grid cell, distinct days, outcome
    rec = []
    for c, ws in bars.items():
        allret = []
        for w, df in ws.items():
            cl = df["close"].values
            idx = np.arange(0, len(cl) - 20, 20)
            allret += list(cl[idx + 20] / cl[idx] - 1)
        drift = np.mean(allret) if allret else np.nan
        for w, df in ws.items():
            d = df.copy(); d["timestamp"] = pd.to_datetime(d["timestamp"]); d = d.reset_index(drop=True)
            ret20 = d["close"] / d["close"].shift(20) - 1
            zp = z_plan.reindex(d["timestamp"]).values
            sit = (zp >= 20) & (ret20.values >= 0)
            cell = np.arange(len(d)) // 20
            for k in np.unique(cell):
                pos = np.where((cell == k) & sit)[0]
                if len(pos) == 0: continue
                p = pos[0]
                if p + 20 >= len(d): continue
                fwd = d["close"].iloc[p + 20] / d["close"].iloc[p] - 1
                rec.append({"coin": c, "window": w, "day": d["timestamp"].iloc[p],
                            "year": d["timestamp"].iloc[p].year, "unusual_short": -(fwd - drift)})
    r = pd.DataFrame(rec)
    out["cases_total"] = len(r)
    out["distinct_days"] = r["day"].nunique()
    out["by_year"] = r.groupby("year").agg(cases=("unusual_short", "size"), days=("day", "nunique"), mean=("unusual_short", "mean"))
    g = r.groupby("day")["unusual_short"].sum()
    m = r["unusual_short"].mean()
    dev = (r["unusual_short"] - m).groupby(r["day"]).sum()
    se = np.sqrt((dev ** 2).sum()) / len(r)
    out["mean_t_sd"] = pd.Series({"mean": m, "t_day_clustered": m / se, "sd_case": r["unusual_short"].std()})
    return out
