def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        # coin mean daily return over all windows
        allr = []
        for w, b in wins.items():
            allr.append(b["close"].pct_change())
        mu1 = pd.concat(allr).mean()
        for w, b in wins.items():
            c = b["close"].reset_index(drop=True)
            r = c.pct_change()
            ac = r.rolling(61, min_periods=61).apply(lambda x: np.corrcoef(x[:-1], x[1:])[0, 1], raw=True)
            sd = r.rolling(60, min_periods=20).std()
            z = r / sd
            n = len(c)
            for h in (1, 2, 3, 5, 10):
                fwd = c.shift(-h) / c - 1
                for i in range(0, n, h):
                    if pd.isna(fwd.iloc[i]) or pd.isna(ac.iloc[i]) or pd.isna(z.iloc[i]) or z.iloc[i] == 0:
                        continue
                    rows.append(dict(coin=coin, w=w, h=h, i=i, ac=ac.iloc[i], z=z.iloc[i],
                                     cont=np.sign(z.iloc[i]) * (fwd.iloc[i] - mu1 * h),
                                     tr=b["regime_trend"].iloc[i], ag=b["regime_agitation"].iloc[i],
                                     ts=b["timestamp"].iloc[i]))
    d = pd.DataFrame(rows)
    d["day"] = pd.to_datetime(d["ts"]).dt.floor("D")
    d["year"] = pd.to_datetime(d["ts"]).dt.year
    d["acpos"] = d["ac"] > 0
    def tday(g):
        s = g.groupby("day")["cont"].sum()
        cnt = g.groupby("day").size()
        m = g["cont"].mean()
        se = s.std() / np.sqrt(len(s)) / cnt.mean() if len(s) > 2 else np.nan
        return pd.Series(dict(n=len(g), days=len(s), mean_bps=m * 1e4, t=m / se if se else np.nan))
    out = {}
    out["by_h_acsign"] = d.groupby(["h", "acpos"]).apply(tday)
    d1 = d[d.h == 1].copy()
    d1["acq"] = pd.qcut(d1["ac"], 5, labels=False)
    out["h1_by_ac_quintile"] = d1.groupby("acq").apply(lambda g: pd.concat([tday(g), pd.Series(dict(ac_mean=g.ac.mean()))]))
    d1["zq"] = pd.cut(d1["z"].abs(), [0, 0.5, 1, 2, 3, 100])
    out["h1_acpos_by_absz"] = d1.groupby(["acpos", "zq"]).apply(tday)
    out["h1_by_trend"] = d1.groupby(["tr", "acpos"]).apply(tday)
    out["h1_by_agit"] = d1.groupby(["ag", "acpos"]).apply(tday)
    out["h1_by_coin"] = d1.groupby(["coin", "acpos"]).apply(tday)
    out["h1_by_year"] = d1.groupby(["year", "acpos"]).apply(tday)
    d1["side"] = np.where(d1.z > 0, "up_day", "down_day")
    out["h1_by_lastday_side"] = d1.groupby(["side", "acpos"]).apply(tday)
    # graded regression: next ret on ac*z
    d1["nxt"] = d1["cont"] * np.sign(d1["z"])
    x = d1["ac"] * d1["z"]
    sl = stats.linregress(x, d1["nxt"])
    out["h1_reg_next_on_ac_x_z"] = pd.Series(dict(slope=sl.slope, t=sl.slope / sl.stderr, n=len(d1)))
    sl2 = stats.linregress(d1["z"], d1["nxt"])
    out["h1_reg_next_on_z"] = pd.Series(dict(slope=sl2.slope, t=sl2.slope / sl2.stderr))
    return out
