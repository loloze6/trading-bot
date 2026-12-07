def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    bars = data["bars"]
    rows = []
    for coin in bars:
        for w, b in bars[coin].items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            b["year"] = b["ts"].dt.year
            b["inreg"] = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            b["pos"] = b["postRebalance_current_allocation"]
            b["nret"] = b["close"].shift(-1) / b["close"] - 1
            b["gain"] = b["pos"] * b["nret"]
            g = (b["inreg"] != b["inreg"].shift()).cumsum()
            b["age"] = b.groupby(g).cumcount() + 1
            b.loc[~b["inreg"], "age"] = np.nan
            b["seg"] = coin + w + g.astype(str)
            for h in (3, 5, 10, 20):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            lowroll = b["close"].rolling(60, min_periods=10)
            b["days_since_low"] = lowroll.apply(lambda x: len(x) - 1 - np.argmin(x), raw=True)
            b["dd60"] = b["close"] / b["close"].rolling(60, min_periods=10).max() - 1
            b["r20"] = b["close"] / b["close"].shift(20) - 1
            b["r5"] = b["close"] / b["close"].shift(5) - 1
            b["fc"] = b["forecast"]
            b["pos_i"] = np.arange(len(b))
            b["coin"] = coin; b["w"] = w
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    R = B[B["inreg"]].dropna(subset=["nret"]).copy()
    cm = B.groupby("coin")["nret"].mean()
    R["exd"] = R["nret"] - R["coin"].map(cm)
    R["agebin"] = pd.cut(R["age"], [0, 10, 20, 30, 40, 60, 1000])
    # daily excess by age, per-day clustered t
    def dayt(df, col):
        d = df.groupby("day")[col].sum()
        return d.mean() / d.std() * np.sqrt(len(d)) if len(d) > 2 else np.nan
    out["age_daily_excess"] = R.groupby("agebin", observed=True).apply(lambda d: pd.Series({
        "n": len(d), "days": d["day"].nunique(), "segs": d["seg"].nunique(),
        "exd_bps": d["exd"].mean()*1e4, "t_day": dayt(d, "exd"), "gain_bps": d["gain"].mean()*1e4,
        "fc": d["fc"].mean()}))
    out["age_by_window"] = R.groupby(["w", "agebin"], observed=True).agg(n=("exd", "size"),
        exd_bps=("exd", lambda x: x.mean()*1e4)).unstack()
    out["age_by_coin"] = R.groupby(["coin", "agebin"], observed=True).agg(exd_bps=("exd", lambda x: x.mean()*1e4)).unstack()
    # segments: how many regime stretches, their lengths, and total return per stretch
    S = R.groupby("seg").agg(coin=("coin", "first"), w=("w", "first"), length=("age", "max"),
        ret=("nret", lambda x: np.prod(1 + x) - 1), gain=("gain", "sum"))
    out["segments"] = S.sort_values("length").reset_index(drop=True)
    # horizons by age (grid of h per segment start not possible; use segment-grid by age)
    for h in (3, 5, 10, 20):
        Gh = R[(R["pos_i"] % h == 0)].dropna(subset=[f"f{h}"])
        dh = B[B["pos_i"] % h == 0].groupby("coin")[f"f{h}"].mean()
        Gh = Gh.assign(ex=Gh[f"f{h}"] - Gh["coin"].map(dh))
        if len(Gh) > 5:
            sl = stats.linregress(Gh["age"], Gh["ex"])
            out[f"slope_age_h{h}"] = f"n={len(Gh)} slope={sl.slope:.5f} t={sl.slope/sl.stderr:.2f}"
            sl2 = stats.linregress(Gh["fc"], Gh["ex"])
            out[f"slope_fc_h{h}"] = f"slope={sl2.slope:.5f} t={sl2.slope/sl2.stderr:.2f}"
    # competing graders on daily excess
    for col in ["age", "days_since_low", "dd60", "r20", "r5"]:
        d = R.dropna(subset=[col, "exd"])
        sl = stats.linregress(d[col], d["exd"])
        out[f"daily_exd_on_{col}"] = f"n={len(d)} slope={sl.slope:.6f} t={sl.slope/sl.stderr:.2f} corr_age={d[col].corr(d['age']):.2f}"
    # multi regression age + days_since_low + dd60
    d = R.dropna(subset=["age", "days_since_low", "dd60", "exd"])
    X = np.column_stack([np.ones(len(d)), d["age"], d["days_since_low"], d["dd60"]])
    beta, *_ = np.linalg.lstsq(X, d["exd"].values, rcond=None)
    res = d["exd"].values - X @ beta
    s2 = res @ res / (len(d) - 4)
    se = np.sqrt(np.diag(s2 * np.linalg.inv(X.T @ X)))
    out["multi_age_dsl_dd60"] = pd.Series(beta / se, index=["const", "age", "days_since_low", "dd60"])
    return out
