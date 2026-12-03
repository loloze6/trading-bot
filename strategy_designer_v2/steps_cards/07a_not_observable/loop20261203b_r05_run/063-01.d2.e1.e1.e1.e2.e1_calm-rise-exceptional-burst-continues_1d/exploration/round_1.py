def explore(data):
    import pandas as pd, numpy as np
    bars = data["bars"]
    out = {}
    rows = []
    case_rows = []
    allrets = {}
    for coin, wins in bars.items():
        rets = []
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            n = len(df)
            for i in range(0, n - 10, 10):
                rets.append(c[i+10]/c[i]-1)
        allrets[coin] = (np.mean(rets) if rets else np.nan, np.std(rets, ddof=1) if len(rets) > 1 else np.nan, len(rets))
    for coin, wins in bars.items():
        mu = allrets[coin][0]
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            ts = pd.to_datetime(df["timestamp"])
            yr = ts.dt.year
            rc = (df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")
            f = df["forecast"].fillna(0)
            raw = df.get("debug_info.components.burst.last_history_value")
            c = df["close"].values
            n = len(df)
            rows.append({"coin": coin, "window": w, "year": int(yr.iloc[0]), "bars": n,
                         "rising_calm": int(rc.sum()), "fc_pos": int((f > 0).sum()),
                         "fc_pos_rc": int(((f > 0) & rc).sum()),
                         "grid_cases": int(sum(1 for i in range(0, n-10, 10) if f.iloc[i] > 0))})
            for i in range(0, n - 10, 10):
                if f.iloc[i] > 0:
                    case_rows.append({"coin": coin, "window": w, "fc": f.iloc[i], "ex": c[i+10]/c[i]-1-mu})
    t = pd.DataFrame(rows)
    out["per_coin"] = t.groupby("coin")[["bars", "rising_calm", "fc_pos", "fc_pos_rc", "grid_cases"]].sum()
    out["per_year"] = t.groupby("year")[["bars", "rising_calm", "fc_pos", "grid_cases"]].sum()
    out["per_window"] = t.groupby("window")[["bars", "rising_calm", "fc_pos", "grid_cases"]].sum()
    cr = pd.DataFrame(case_rows)
    if len(cr):
        out["cases_summary"] = pd.Series({"n": len(cr), "mean_ex": cr.ex.mean(), "sd_ex": cr.ex.std(),
                                          "t": cr.ex.mean()/(cr.ex.std()/np.sqrt(len(cr))),
                                          "fc_mean": cr.fc.mean(), "fc_median": cr.fc.median(),
                                          "corr_fc_ex": cr[["fc", "ex"]].corr().iloc[0, 1]})
    # share of rising calm bars with forecast > 0, and forecast distribution in rising calm
    allb = pd.concat([d.assign(coin=k) for k, ws in bars.items() for d in ws.values()])
    rcb = allb[(allb.regime_trend == "rising") & (allb.regime_agitation == "calm")]
    out["fc_dist_in_rc"] = rcb["forecast"].fillna(0).describe(percentiles=[.25, .5, .75, .9])
    out["share_fc_pos_in_rc"] = float((rcb["forecast"].fillna(0) > 0).mean())
    out["regime_shares"] = (allb.regime_trend + "_" + allb.regime_agitation).value_counts(normalize=True)
    out["coin_usual"] = pd.DataFrame(allrets, index=["mean10", "sd10", "n"]).T
    return out
