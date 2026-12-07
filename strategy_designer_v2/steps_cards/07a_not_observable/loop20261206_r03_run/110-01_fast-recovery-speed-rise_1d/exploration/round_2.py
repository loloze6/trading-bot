def explore(data):
    import numpy as np, pandas as pd
    bars = data["bars"]
    # normal 5-bar drift per coin over all explore windows (non-overlapping grid)
    drift, usual = {}, {}
    for coin, wins in bars.items():
        rets = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - 5, 5)
            rets += list(c[idx + 5] / c[idx] - 1)
        rets = np.array(rets)
        drift[coin] = rets.mean(); usual[coin] = rets.std(ddof=1)
    cases = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            fc = b["forecast"].fillna(0).values
            c = b["close"].values
            ts = pd.to_datetime(b["timestamp"])
            rise = np.r_[fc[0] >= 2, (fc[1:] - fc[:-1]) >= 2]
            n = len(b)
            for start in range(0, n, 5):
                sel = np.where(rise[start:start + 5])[0]
                if len(sel) == 0:
                    continue
                t = start + sel[0]
                if t + 5 >= n:
                    cases.append(dict(coin=coin, window=w, year=ts.iloc[t].year, day=ts.iloc[t].normalize(), total=np.nan))
                    continue
                tot = c[t + 5] / c[t] - 1
                cases.append(dict(coin=coin, window=w, year=ts.iloc[t].year, day=ts.iloc[t].normalize(),
                                  total=tot, unusual=tot - drift[coin], strength=(tot - drift[coin]) / usual[coin]))
    df = pd.DataFrame(cases)
    ok = df.dropna(subset=["total"])
    d = ok.groupby("day")["unusual"].sum()
    summary = pd.Series({
        "cases": len(df), "cases_with_outcome": len(ok), "distinct_days": df["day"].nunique(),
        "mean_unusual": ok["unusual"].mean(), "sd_unusual": ok["unusual"].std(ddof=1),
        "t_day": d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 1 else np.nan,
        "share_positive": (ok["unusual"] > 0).mean(), "mean_strength": ok["strength"].mean(),
        "cases_needed_t2_at_this_mean_sd": (2 * ok["unusual"].std(ddof=1) / ok["unusual"].mean()) ** 2,
    })
    by_year = ok.groupby("year")["unusual"].agg(["count", "mean"])
    by_coin = ok.groupby("coin")["unusual"].agg(["count", "mean"])
    # rising agitated coin-days per coin, and cases per 1000 such days
    ra = {coin: sum(int(((b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")).sum()) for b in wins.values())
          for coin, wins in bars.items()}
    rate = pd.DataFrame({"ra_bars": pd.Series(ra), "cases": df.groupby("coin").size()}).fillna(0)
    rate["cases_per_1000_ra_bars"] = 1000 * rate["cases"] / rate["ra_bars"]
    return {"summary": summary, "by_year": by_year, "by_coin": by_coin, "rate": rate,
            "drift_usual": pd.DataFrame({"drift": pd.Series(drift), "usual": pd.Series(usual)})}
