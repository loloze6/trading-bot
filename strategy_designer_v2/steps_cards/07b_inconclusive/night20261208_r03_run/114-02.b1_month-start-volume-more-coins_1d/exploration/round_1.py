def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    allret = {}
    for coin, wins in data["bars"].items():
        # coin mean returns over all windows (non-overlapping grids) per horizon
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"])
            c = b["close"].values; v = b["volume"].values
            n = len(b)
            # same weekday volume ratio over past 12 weeks
            vr = np.full(n, np.nan)
            for i in range(n):
                idx = [i - 7*k for k in range(1, 13) if i - 7*k >= 0]
                if len(idx) >= 4:
                    m = np.mean(v[idx])
                    if m > 0: vr[i] = v[i] / m
            for i in range(n):
                r = {"coin": coin, "win": w, "i": i, "dom": ts[i].day,
                     "dim": ts[i].days_in_month, "vr": vr[i],
                     "fc": b["forecast"].iloc[i], "trend": b["regime_trend"].iloc[i],
                     "agit": b["regime_agitation"].iloc[i], "year": ts[i].year}
                for h in (1, 2, 3, 5):
                    r[f"r{h}"] = c[i+h]/c[i]-1 if i+h < n else np.nan
                r["r1prev"] = c[i]/c[i-1]-1 if i >= 1 else np.nan
                rows.append(r)
    df = pd.DataFrame(rows)
    # coin drift per horizon from non-overlapping grids
    for h in (1, 2, 3, 5):
        g = df[df["i"] % h == 0].groupby("coin")[f"r{h}"].mean()
        df[f"x{h}"] = df[f"r{h}"] - df["coin"].map(g)
    # turn of month position: days from month end
    df["pos"] = np.where(df["dom"] <= 5, df["dom"], df["dom"] - df["dim"])  # last day -> 0
    out = {}
    # daily return (close prev->close today) by day position
    d = df[(df["pos"] >= -3) & (df["pos"] <= 5)]
    g = d.groupby("pos")["r1prev"].agg(["mean", "count", "std"])
    g["t"] = g["mean"] / (g["std"] / np.sqrt(g["count"]))
    other = df[(df["pos"] < -3) | (df["pos"] > 5)]["r1prev"]
    g.loc["other"] = [other.mean(), other.count(), other.std(), other.mean()/(other.std()/np.sqrt(other.count()))]
    out["day_return_by_turn_pos (0=last day)"] = g
    # volume ratio by position
    out["vol_ratio_by_pos"] = df.groupby(np.clip(df["pos"], -4, 6))["vr"].median()
    # first-of-month cases
    f = df[df["dom"] == 1].dropna(subset=["vr", "x2"]).copy()
    f["lvr"] = np.log(f["vr"])
    res = {}
    for h in (1, 2, 3, 5):
        ff = f.dropna(subset=[f"x{h}"])
        sl, ic, rr, p, se = stats.linregress(ff["lvr"], ff[f"x{h}"])
        q = ff["lvr"].quantile([1/3, 2/3])
        top = ff[ff["lvr"] >= q.iloc[1]][f"x{h}"].mean(); bot = ff[ff["lvr"] <= q.iloc[0]][f"x{h}"].mean()
        res[h] = {"n": len(ff), "slope_logvr": sl, "t": sl/se, "mean_x": ff[f"x{h}"].mean(),
                  "t_mean": ff[f"x{h}"].mean()/(ff[f"x{h}"].std()/np.sqrt(len(ff))), "top_minus_bot": top-bot}
    out["first_day_cases_by_horizon"] = pd.DataFrame(res).T
    # by trend regime
    def grp(col):
        rr = {}
        for k, ff in f.groupby(col):
            if len(ff) < 10: continue
            sl, ic, r_, p, se = stats.linregress(ff["lvr"], ff["x2"])
            rr[k] = {"n": len(ff), "slope": sl, "t": sl/se, "mean_x2": ff["x2"].mean()}
        return pd.DataFrame(rr).T
    out["by_trend"] = grp("trend")
    out["by_agit"] = grp("agit")
    out["by_coin"] = grp("coin")
    f["vrq"] = pd.qcut(f["lvr"], 5, labels=False)
    out["x2_by_vr_quintile"] = f.groupby("vrq").agg(vr=("vr", "median"), x2=("x2", "mean"), x3=("x3", "mean"), n=("x2", "count"))
    f["sign"] = np.sign(f["fc"])
    out["fc_vs_vr_corr"] = f[["fc", "vr"]].corr().iloc[0, 1]
    return out
