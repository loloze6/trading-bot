def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"]); c = b["close"].values; v = b["volume"].values; n = len(b)
            vr = np.full(n, np.nan)
            for i in range(n):
                idx = [i-7*k for k in range(1,13) if i-7*k >= 0]
                if len(idx) >= 4:
                    m = np.mean(v[idx]); 
                    if m > 0: vr[i] = v[i]/m
            for i in range(n):
                r = {"coin": coin, "win": w, "i": i, "date": ts[i].normalize(), "dom": ts[i].day,
                     "dim": ts[i].days_in_month, "vr": vr[i], "year": ts[i].year,
                     "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i]}
                r["r1prev"] = c[i]/c[i-1]-1 if i >= 1 else np.nan
                for h in (2, 4):
                    r[f"r{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                r["mret20"] = c[i]/c[i-20]-1 if i >= 20 else np.nan
                rows.append(r)
    df = pd.DataFrame(rows)
    for h in (2, 4):
        g = df[df["i"] % h == 0].groupby("coin")[f"r{h}"].mean()
        df[f"x{h}"] = df[f"r{h}"] - df["coin"].map(g)
    df["pos"] = np.where(df["dom"] <= 5, df["dom"], df["dom"] - df["dim"])
    df["turn"] = df["pos"].between(-1, 3)
    drift1 = df.groupby("coin")["r1prev"].mean()
    df["x1"] = df["r1prev"] - df["coin"].map(drift1)
    out = {}
    # date-clustered: per date mean excess daily return, turn vs other
    dd = df.dropna(subset=["x1"]).groupby(["date", "turn"])["x1"].mean().reset_index()
    a = dd[dd["turn"]]["x1"]; o = dd[~dd["turn"]]["x1"]
    tt = stats.ttest_ind(a, o, equal_var=False)
    out["turn_minus_other_daily_by_date"] = pd.Series({"turn_mean": a.mean(), "other_mean": o.mean(), "n_turn_days": len(a), "n_other_days": len(o), "welch_t": tt.statistic})
    # by year
    dy = df.dropna(subset=["x1"]).groupby(["year", "turn"])["x1"].mean().unstack()
    dy["diff"] = dy[True] - dy[False]
    dy["n_cases"] = df[df["turn"]].groupby("year")["x1"].count()
    out["turn_minus_other_by_year"] = dy
    # by window
    dw = df.dropna(subset=["x1"]).groupby(["win", "turn"])["x1"].mean().unstack()
    dw["diff"] = dw[True] - dw[False]
    out["share_windows_positive"] = pd.Series({"share": (dw["diff"] > 0).mean(), "n": len(dw)})
    # volume: same-weekday ratio turn vs other
    out["vol_ratio_turn_vs_other"] = df.groupby("turn")["vr"].agg(["median", "mean", "count"])
    # by regime on turn days
    out["turn_excess_by_trend"] = df[df["turn"]].groupby("trend")["x1"].agg(["mean", "count"])
    out["turn_excess_by_agit"] = df[df["turn"]].groupby("agit")["x1"].agg(["mean", "count"])
    # graded candidates on last day of month close (pos 0): 4-day forward excess vs past 20-day return, and vs vr
    f = df[(df["pos"] == 0)].dropna(subset=["x4", "mret20"])
    res = {}
    for col in ("mret20", "vr"):
        ff = f.dropna(subset=[col])
        sl, ic, rr, p, se = stats.linregress(ff[col], ff["x4"])
        res[col] = {"n": len(ff), "slope": sl, "t": sl/se, "mean_x4": ff["x4"].mean(), "t_mean": ff["x4"].mean()/(ff["x4"].std()/np.sqrt(len(ff)))}
    out["lastday_close_x4"] = pd.DataFrame(res).T
    # per-date mean x4 from last-day close, t clustered
    pdm = f.groupby("date")["x4"].mean()
    out["lastday_x4_by_date"] = pd.Series({"mean": pdm.mean(), "t": pdm.mean()/(pdm.std()/np.sqrt(len(pdm))), "dates": len(pdm)})
    f["q"] = pd.qcut(f["mret20"], 3, labels=False)
    out["lastday_x4_by_past20_tercile"] = f.groupby("q").agg(m20=("mret20", "median"), x4=("x4", "mean"), n=("x4", "count"))
    return out
