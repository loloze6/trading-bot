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
            b["r1"] = c.pct_change()               # return of the day ending at close t
            b["fwd1"] = c.shift(-1)/c - 1
            b["fwd5"] = c.shift(-5)/c - 1
            b["dom"] = b["ts"].dt.day
            b["wd"] = b["ts"].dt.weekday
            b["dim"] = b["ts"].dt.days_in_month
            b["is_last"] = (b["dom"] == b["dim"])
            # same-weekday volume ratio over 12 prior weeks
            lag = pd.concat([v.shift(7*k) for k in range(1, 13)], axis=1)
            b["wdratio"] = v / lag.mean(axis=1)
            b["lv"] = np.log(b["wdratio"])
            b["absr_z"] = b["r1"] / b["r1"].rolling(60, min_periods=30).std().shift(1)
            b["vol60"] = b["r1"].rolling(60, min_periods=30).std()
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            rows.append(b)
    df = pd.concat(rows, ignore_index=True)
    df["year"] = df["ts"].dt.year

    def tstat(x):
        x = x.dropna()
        if len(x) < 3: return np.nan
        return x.mean() / (x.std(ddof=1) / np.sqrt(len(x)))

    # 1) day-of-month: the day's own return (r1), relative to coin mean
    df["r1x"] = df["r1"] - df.groupby("coin")["r1"].transform("mean")
    g = df.groupby("dom")["r1x"]
    out["dom_day_return_excess"] = pd.DataFrame({"mean_bps": g.mean()*1e4, "t": g.apply(tstat), "n": g.count()}).round(2)
    # turn of month buckets
    def tom(r):
        if r["is_last"]: return "last"
        if r["dom"] <= 3: return f"d{r['dom']}"
        if r["dom"] <= 10: return "d4_10"
        if r["dom"] >= r["dim"]-3: return "last4_2"
        return "mid"
    df["tom"] = df.apply(tom, axis=1)
    g = df.groupby("tom")["r1x"]
    out["tom_day_return_excess"] = pd.DataFrame({"mean_bps": g.mean()*1e4, "t": g.apply(tstat), "n": g.count()}).round(2)
    g = df.groupby("tom")["lv"]
    out["tom_log_wdvolratio"] = pd.DataFrame({"mean": g.mean(), "t": g.apply(tstat), "n": g.count()}).round(3)

    # 2) day-1 bars: forward 5-day by volume ratio quintile (non-overlapping by construction)
    d1 = df[(df["dom"] == 1)].dropna(subset=["fwd5", "wdratio"]).copy()
    m5 = {}
    for coin, wins in data["bars"].items():
        rs = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            rs += list(c[5::5]/c[:-5:5][:len(c[5::5])] - 1)
        m5[coin] = np.mean(rs) if rs else np.nan
    d1["x5"] = d1["fwd5"] - d1["coin"].map(m5)
    d1["q"] = pd.qcut(d1["wdratio"], 4, labels=False)
    g = d1.groupby("q")
    out["day1_fwd5x_by_volq"] = pd.DataFrame({"ratio_med": g["wdratio"].median(), "x5_bps": g["x5"].mean()*1e4,
                                              "t": g["x5"].apply(tstat), "n": g["x5"].count()}).round(2)
    sl = stats.linregress(d1["lv"], d1["x5"])
    out["day1_slope_x5_on_logratio"] = f"slope={sl.slope:.4f} t={sl.slope/sl.stderr:.2f} n={len(d1)}"
    # 1-day forward from day 1 and from last day
    for k, sub in [("last", df[df["is_last"]]), ("d1", df[df["dom"] == 1])]:
        sub = sub.dropna(subset=["fwd1"])
        out[f"{k}_fwd1_mean_bps_t"] = f"{(sub['fwd1']-sub['coin'].map(df.groupby('coin')['r1'].mean())).mean()*1e4:.1f} t={tstat(sub['fwd1']-sub['coin'].map(df.groupby('coin')['r1'].mean())):.2f} n={len(sub)}"

    # 3) weekday
    g = df.groupby("wd")["r1x"]
    out["weekday_return_excess"] = pd.DataFrame({"mean_bps": g.mean()*1e4, "t": g.apply(tstat), "n": g.count()}).round(2)

    # 4) next-day return after large moves (z of today's return), by regime
    df["fx1"] = df["fwd1"] - df.groupby("coin")["r1"].transform("mean")
    df["zb"] = pd.cut(df["absr_z"], [-99, -2, -1, 1, 2, 99])
    g = df.groupby("zb", observed=True)["fx1"]
    out["next1_after_zmove"] = pd.DataFrame({"mean_bps": g.mean()*1e4, "t": g.apply(tstat), "n": g.count()}).round(2)
    df["reg"] = df["regime_trend"].astype(str) + "_" + df["regime_agitation"].astype(str)
    big = df[df["absr_z"].abs() > 2].copy()
    big["signed"] = np.sign(big["absr_z"]) * big["fx1"]
    g = big.groupby("reg")["signed"]
    out["after_bigmove_continuation_by_regime"] = pd.DataFrame({"mean_bps": g.mean()*1e4, "t": g.apply(tstat), "n": g.count()}).round(2)
    # 5-day after large moves non-overlap-ish (bigmove only, sparse)
    big5 = big.dropna(subset=["fwd5"]).copy()
    big5["s5"] = np.sign(big5["absr_z"]) * (big5["fwd5"] - big5["coin"].map(m5))
    g = big5.groupby(["reg", np.sign(big5["absr_z"])])["s5"]
    out["after_bigmove_5d_signed_by_regime_dir"] = pd.DataFrame({"mean_bps": g.mean()*1e4, "t": g.apply(tstat), "n": g.count()}).round(2)

    # 5) next-day by volatility level quintile
    df["vq"] = df.groupby("coin")["vol60"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    g = df.groupby("vq")["fx1"]
    out["next1_by_vol_quintile"] = pd.DataFrame({"mean_bps": g.mean()*1e4, "t": g.apply(tstat), "n": g.count()}).round(2)
    # regime overall next-day
    g = df.groupby("reg")["fx1"]
    out["next1_by_regime"] = pd.DataFrame({"mean_bps": g.mean()*1e4, "t": g.apply(tstat), "n": g.count()}).round(2)
    # high volume day (any day) and next-day by sign of day
    df["vb"] = pd.qcut(df["lv"], 5, labels=False, duplicates="drop")
    df["sgn"] = np.sign(df["r1"])
    g = df.groupby(["vb", "sgn"])["fx1"]
    out["next1_by_volratio_q_and_daysign"] = pd.DataFrame({"mean_bps": g.mean()*1e4, "t": g.apply(tstat), "n": g.count()}).round(2)

    # 6) book: positions share and active bars by dom
    act = df[df["postRebalance_current_allocation"].abs() > 1e-6]
    out["active_bars_by_dom"] = act.groupby("dom").size().head(12)
    out["active_fc_nonzero_by_dom"] = df[df["forecast"] != 0].groupby("dom").size().head(12)
    # trades
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            t = t.copy(); t["coin"] = coin; tr.append(t)
    if tr:
        T = pd.concat(tr)
        out["trades_summary"] = pd.DataFrame({"n": [len(T)], "mean_pl": [T["profit_loss_percent"].mean()],
                                              "mean_net": [T["net_profit_loss_percent"].mean()],
                                              "med_days": [T["duration_minutes"].median()/1440],
                                              "win": [(T["profit_loss_percent"] > 0).mean()]}).round(3)
    return out
