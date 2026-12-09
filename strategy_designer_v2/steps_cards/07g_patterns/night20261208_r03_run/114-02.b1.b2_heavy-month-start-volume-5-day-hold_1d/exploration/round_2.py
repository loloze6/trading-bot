def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"], utc=True)
            b = b.sort_values("ts").reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            b["r1"] = c.pct_change()
            for h in (1, 2, 3, 5):
                b[f"f{h}"] = c.shift(-h)/c - 1
            lag = pd.concat([v.shift(7*k) for k in range(1, 13)], axis=1)
            b["wdratio"] = v / lag.mean(axis=1)
            b["lv"] = np.log(b["wdratio"])
            sd = b["r1"].rolling(60, min_periods=30).std().shift(1)
            b["z"] = b["r1"] / sd
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["dom"] = b["ts"].dt.day
            b["is_last"] = b["dom"] == b["ts"].dt.days_in_month
            b["date"] = b["ts"].dt.floor("D")
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    df["year"] = df["ts"].dt.year
    df["reg"] = df["regime_trend"].astype(str) + "_" + df["regime_agitation"].astype(str)
    # coin drift per horizon on non-overlapping grids
    drift = {}
    for h in (1, 2, 3, 5):
        d = {}
        for coin, g in df.groupby("coin"):
            rs = []
            for w, gw in g.groupby("win"):
                cc = gw["close"].values
                idx = np.arange(0, len(cc)-h, h)
                rs += list(cc[idx+h]/cc[idx]-1)
            d[coin] = np.mean(rs)
        drift[h] = d
    for h in (1, 2, 3, 5):
        df[f"x{h}"] = df[f"f{h}"] - df["coin"].map(drift[h])

    def dt(sub, col):
        s = sub.dropna(subset=[col]).groupby("date")[col].sum()
        # day-clustered t: mean per case over se from day sums
        n = sub[col].notna().sum()
        if len(s) < 5: return (np.nan, np.nan, n, len(s))
        m = s.sum()/n
        dev = sub.dropna(subset=[col]).assign(d=lambda x: x[col]-m).groupby("date")["d"].sum()
        se = np.sqrt((dev**2).sum())/n
        return (round(m*1e4, 1), round(m/se, 2), int(n), len(s))

    # A) down day with heavy volume: grade = -z * lv (only down days, lv>0)
    df["down"] = df["r1"] < 0
    df["vq"] = pd.qcut(df["lv"], 5, labels=False, duplicates="drop")
    res = {}
    for h in (1, 2, 3, 5):
        for q in range(5):
            sub = df[df["down"] & (df["vq"] == q) & ((df["pos"] % h) == 0)]
            res[(h, q)] = dt(sub, f"x{h}")
    out["down_day_by_volq_fwd_dayclustered"] = pd.DataFrame(res, index=["mean_bps", "t", "n", "days"]).T
    res = {}
    for h in (1, 3):
        for q in range(5):
            sub = df[(~df["down"]) & (df["vq"] == q) & ((df["pos"] % h) == 0)]
            res[(h, q)] = dt(sub, f"x{h}")
    out["up_day_by_volq_fwd_dayclustered"] = pd.DataFrame(res, index=["mean_bps", "t", "n", "days"]).T
    # graded: down days, heavy vol (lv>0): regress x1 on grade
    s = df[df["down"] & (df["lv"] > 0)].dropna(subset=["x1", "z"]).copy()
    s["grade"] = (-s["z"]).clip(lower=0) * s["lv"]
    s["gq"] = pd.qcut(s["grade"], 4, labels=False, duplicates="drop")
    res = {q: dt(s[s["gq"] == q], "x1") for q in sorted(s["gq"].dropna().unique())}
    out["heavy_down_grade_quartile_x1"] = pd.DataFrame(res, index=["mean_bps", "t", "n", "days"]).T
    # by regime, by year, by coin (heavy down: top vol quintile)
    hd = df[df["down"] & (df["vq"] == 4)]
    out["heavy_down_x1_by_reg"] = pd.DataFrame({k: dt(g, "x1") for k, g in hd.groupby("reg")}, index=["mean_bps", "t", "n", "days"]).T
    out["heavy_down_x1_by_year"] = pd.DataFrame({k: dt(g, "x1") for k, g in hd.groupby("year")}, index=["mean_bps", "t", "n", "days"]).T
    out["heavy_down_x1_by_coin"] = pd.DataFrame({k: dt(g, "x1") for k, g in hd.groupby("coin")}, index=["mean_bps", "t", "n", "days"]).T
    out["heavy_down_x1_by_trend"] = pd.DataFrame({k: dt(g, "x1") for k, g in hd.groupby("regime_trend")}, index=["mean_bps", "t", "n", "days"]).T
    out["heavy_down_x1_by_agit"] = pd.DataFrame({k: dt(g, "x1") for k, g in hd.groupby("regime_agitation")}, index=["mean_bps", "t", "n", "days"]).T
    # B) turn of month, day-clustered
    def tom(r):
        if r["is_last"]: return "last"
        if r["dom"] <= 3: return "d1_3"
        return "other"
    df["tom"] = np.where(df["is_last"], "last", np.where(df["dom"] <= 3, "d1_3", "other"))
    df["r1x"] = df["r1"] - df["coin"].map(drift[1])
    out["tom_dayreturn_dayclustered"] = pd.DataFrame({k: dt(g, "r1x") for k, g in df.groupby("tom")}, index=["mean_bps", "t", "n", "days"]).T
    out["dom10_21_check_dayclustered"] = pd.DataFrame({k: dt(g, "r1x") for k, g in df[df["dom"].isin([6, 10, 13, 21])].groupby("dom")}, index=["mean_bps", "t", "n", "days"]).T
    # day1 heavy volume -> 5d, day clustered, and by year
    d1 = df[(df["dom"] == 1)]
    out["d1_fwd5_by_heavy"] = pd.DataFrame({k: dt(g, "x5") for k, g in d1.groupby(d1["wdratio"] >= 1)}, index=["mean_bps", "t", "n", "days"]).T
    # C) book: by regime
    act = df[df["postRebalance_current_allocation"].abs() > 1e-6]
    out["book_active_reg"] = act.groupby("reg").size()
    return out
