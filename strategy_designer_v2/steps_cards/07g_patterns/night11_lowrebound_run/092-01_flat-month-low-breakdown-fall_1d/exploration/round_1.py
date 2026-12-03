def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            n = len(b)
            if n < 40: continue
            r1 = c.pct_change()
            ret30 = c / c.shift(30) - 1
            lo = c.rolling(30, min_periods=30).min(); hi = c.rolling(30, min_periods=30).max()
            mid = (hi + lo) / 2; half = (hi - lo) / 2
            pos = (c - mid) / half
            ret5p = c / c.shift(5) - 1
            ret60 = c / c.shift(60) - 1
            vol10 = r1.rolling(10).std(); vol30 = r1.rolling(30).std()
            rng = (b["high"] - b["low"]) / c
            cpos = (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)
            vrel = b["volume"] / b["volume"].rolling(20).mean()
            fwd = c.shift(-H) / c - 1
            fwd1 = c.shift(-1) / c - 1
            for i in range(0, n - H, H):
                rows.append(dict(coin=coin, w=w, year=b["timestamp"].iloc[i].year if hasattr(b["timestamp"].iloc[i], "year") else pd.to_datetime(b["timestamp"].iloc[i]).year,
                                 wd=pd.to_datetime(b["timestamp"].iloc[i]).weekday(),
                                 pos=pos.iloc[i], ret30=ret30.iloc[i], ret5p=ret5p.iloc[i], ret60=ret60.iloc[i],
                                 r1=r1.iloc[i], volratio=(vol10/vol30).iloc[i], vol30=vol30.iloc[i], rng=rng.iloc[i],
                                 cpos=cpos.iloc[i], vrel=vrel.iloc[i], fwd=fwd.iloc[i],
                                 fc=b["forecast"].iloc[i], day=str(pd.to_datetime(b["timestamp"].iloc[i]).date())))
    d = pd.DataFrame(rows).dropna(subset=["fwd"])
    drift = d.groupby("coin")["fwd"].mean()
    d["ex"] = d["fwd"] - d["coin"].map(drift)
    sd = d.groupby("coin")["fwd"].std()
    d["z"] = d["ex"] / d["coin"].map(sd)
    def summ(g):
        dd = g.groupby("day")["ex"].sum()
        m = g["ex"].mean(); 
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        return pd.Series({"n": len(g), "days": len(dd), "mean_ex": m, "mean_z": g["z"].mean(), "t_day": t, "mean_total": g["fwd"].mean()})
    out = {}
    dv = d.dropna(subset=["pos", "ret30"])
    out["by_rangepos"] = dv.groupby(pd.cut(dv["pos"], [-1.01, -0.8, -0.4, 0, 0.4, 0.8, 1.01])).apply(summ)
    low = dv[dv["pos"] <= -0.8]
    sz = low["ret30"] / low["coin"].map(dv.groupby("coin")["ret30"].std())
    out["low_by_ret30z"] = low.groupby(pd.qcut(sz, 5)).apply(summ)
    high = dv[dv["pos"] >= 0.8]
    szh = high["ret30"] / high["coin"].map(dv.groupby("coin")["ret30"].std())
    out["high_by_ret30z"] = high.groupby(pd.qcut(szh, 5)).apply(summ)
    out["all_by_ret30_q"] = dv.groupby(pd.qcut(dv["ret30"].rank(pct=True), 5)).apply(summ)
    dd = d.dropna(subset=["ret5p"])
    out["all_by_ret5p_q"] = dd.groupby(pd.qcut(dd.groupby("coin")["ret5p"].rank(pct=True), 5)).apply(summ)
    dd = d.dropna(subset=["r1"])
    out["all_by_r1_q"] = dd.groupby(pd.qcut(dd.groupby("coin")["r1"].rank(pct=True), 5)).apply(summ)
    dd = d.dropna(subset=["volratio"])
    out["all_by_volratio_q"] = dd.groupby(pd.qcut(dd["volratio"], 5)).apply(summ)
    dd = d.dropna(subset=["vrel"])
    out["all_by_vrel_q"] = dd.groupby(pd.qcut(dd["vrel"], 5)).apply(summ)
    dd = d.dropna(subset=["cpos"])
    out["all_by_closepos_q"] = dd.groupby(pd.qcut(dd["cpos"], 5)).apply(summ)
    dd = d.dropna(subset=["ret60"])
    out["all_by_trend60"] = dd.groupby(pd.cut(dd["ret60"], [-10, -0.1, 0.1, 100])).apply(summ)
    out["by_weekday"] = d.groupby("wd").apply(summ)
    out["by_window"] = d.groupby("w").apply(summ)
    out["low_by_window"] = low.groupby("w").apply(summ)
    return out
