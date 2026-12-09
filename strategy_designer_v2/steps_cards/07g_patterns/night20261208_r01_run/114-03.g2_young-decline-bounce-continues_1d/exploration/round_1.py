def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 10
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            tr = b["regime_trend"].astype(str).values
            ag = b["regime_agitation"].astype(str).values
            # age of falling state inside window (consecutive falling days), capped info
            age = np.zeros(n); run = 0
            for i in range(n):
                run = run + 1 if tr[i] == "falling" else 0
                age[i] = run
            # first age valid only if window starts in falling: flag
            first_fall = tr[0] == "falling"
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n - H, H):
                r10p = c[i] / c[i - 10] - 1 if i >= 10 else np.nan
                r3p = c[i] / c[i - 3] - 1 if i >= 3 else np.nan
                r1p = c[i] / c[i - 1] - 1 if i >= 1 else np.nan
                vol20 = np.std(np.diff(np.log(c[max(0, i - 20):i + 1]))) if i >= 20 else np.nan
                rows.append(dict(coin=coin, w=w, i=i, fwd=c[i + H] / c[i] - 1, trend=tr[i], agit=ag[i],
                                 age=age[i], left_censored=first_fall and age[i] == i + 1,
                                 r10p=r10p, r3p=r3p, r1p=r1p, vol20=vol20, wd=ts.iloc[i].weekday(),
                                 alloc=float(b["postRebalance_current_allocation"].iloc[i]),
                                 fc=float(b["forecast"].iloc[i])))
    d = pd.DataFrame(rows)
    drift = d.groupby("coin")["fwd"].mean()
    d["ex"] = d["fwd"] - d["coin"].map(drift)
    def summ(g):
        x = g["ex"].dropna()
        return pd.Series(dict(n=len(x), mean=x.mean(), t=x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan, share_up=(g["fwd"] > 0).mean()))
    out = {}
    out["drift_per_coin"] = drift
    out["by_regime"] = d.groupby(["trend", "agit"]).apply(summ)
    f = d[(d.trend == "falling") & (~d.left_censored)].copy()
    f["age_b"] = pd.cut(f["age"], [0, 30, 50, 80, 120, 2000])
    out["falling_by_age"] = f.groupby("age_b").apply(summ)
    out["falling_by_age_agit"] = f.groupby(["agit", "age_b"]).apply(summ)
    fa = d[d.trend == "falling"].copy()
    fa["r10_q"] = pd.qcut(fa["r10p"], 5, labels=False)
    out["falling_by_r10_quint"] = fa.groupby("r10_q").apply(summ)
    fa["r10_q_agit"] = fa["agit"]
    out["falling_r10_by_agit"] = fa.groupby(["agit", "r10_q"]).apply(summ)
    fa["vol_q"] = pd.qcut(fa["vol20"], 4, labels=False)
    out["falling_by_vol20"] = fa.groupby("vol_q").apply(summ)
    for tname in ["rising", "choppy"]:
        x = d[d.trend == tname].copy()
        x["r10_q"] = pd.qcut(x["r10p"], 5, labels=False)
        out[f"{tname}_by_r10_quint"] = x.groupby("r10_q").apply(summ)
    d["r10_q"] = d.groupby("trend")["r10p"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    out["falling_by_wd"] = fa.groupby("wd").apply(summ)
    # book days by agitation
    dr = []
    for coin, ws in data["days"].items():
        for w, dd in ws.items():
            b = data["bars"][coin][w]
            tmp = dd.copy()
            tmp["trend"] = b["regime_trend"].values[:len(tmp)] if len(b) == len(tmp) else np.nan
            tmp["agit"] = b["regime_agitation"].values[:len(tmp)] if len(b) == len(tmp) else np.nan
            tmp["nb"] = tmp["book_return"]; tmp["coin"] = coin
            # attribute next-day book return to today's regime
            tmp["book_next"] = tmp["book_return"].shift(-1); tmp["coin_next"] = tmp["coin_return"].shift(-1)
            dr.append(tmp)
    D = pd.concat(dr)
    Df = D[D.trend == "falling"]
    out["book_falling_by_agit"] = Df.groupby("agit")[["book_next", "coin_next"]].agg(["mean", "count"])
    return out
