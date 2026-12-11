def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = [3, 5, 10]
    rows = []
    drift = {}
    usual = {}
    for coin, ws in data["bars"].items():
        for h in H:
            rr = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rr) if rr else np.nan
            usual[(coin, h)] = np.std(rr, ddof=1) if len(rr) > 2 else np.nan
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; vals = c.values
            r = c.pct_change()
            sd30 = r.rolling(30, min_periods=20).std()
            hi = c.rolling(90, min_periods=20).max()
            age = np.full(len(c), np.nan)
            for i in range(len(c)):
                lo = max(0, i - 89); seg = vals[lo:i + 1]
                age[i] = int(np.argmax(seg[::-1] == seg.max()))
            depth = (1 - c / hi) / sd30
            lo90 = c.rolling(90, min_periods=20).min()
            near_low = (c / lo90 - 1) / sd30
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            for h in H:
                for i in np.arange(0, len(c) - h, h):
                    if not fa.iloc[i]:
                        continue
                    tot = vals[i + h] / vals[i] - 1
                    rows.append(dict(coin=coin, w=w, h=h, fc=b["forecast"].iloc[i], depth=depth.iloc[i],
                                     age=age[i], nl=near_low.iloc[i],
                                     ex=tot - drift[(coin, h)], st=(tot - drift[(coin, h)]) / usual[(coin, h)],
                                     tot=tot, day=str(b["timestamp"].iloc[i])[:10],
                                     year=pd.Timestamp(b["timestamp"].iloc[i]).year))
    d = pd.DataFrame(rows).dropna(subset=["depth", "age"])
    def ct(g):
        m = g["ex"].mean()
        s = (g["ex"] - m).groupby(g["day"]).sum()
        G = len(s)
        se = np.sqrt((s ** 2).sum() * G / max(G - 1, 1)) / len(g)
        return pd.Series({"n": len(g), "days": G, "mean_ex": m, "t_day": m / se if se > 0 else np.nan,
                          "strength": g["st"].mean(), "mean_tot": g["tot"].mean()})
    out = {}
    d["dq"] = d.groupby("h")["depth"].transform(lambda x: pd.qcut(x.rank(method="first"), 3, labels=["shallow", "mid", "deep"]))
    d["fq"] = d.groupby("h")["fc"].transform(lambda x: pd.qcut(x.rank(method="first"), 3, labels=["lowF", "midF", "highF"]))
    d["old"] = np.where(d["age"] >= 41, "age41+", "age<41")
    out["depth_terc_dayt"] = d.groupby(["h", "dq"]).apply(ct)
    out["forecast_terc_dayt"] = d.groupby(["h", "fq"]).apply(ct)
    out["depth_terc_x_old_h5h10"] = d[d.h.isin([5, 10])].groupby(["h", "old", "dq"]).apply(ct)
    out["deep_h5_by_coin"] = d[(d.h == 5) & (d.dq == "deep")].groupby("coin").apply(ct)
    out["deep_h5_by_year"] = d[(d.h == 5) & (d.dq == "deep")].groupby("year").apply(ct)
    out["deep_h5_by_window_sign"] = pd.Series({"windows": d[(d.h == 5) & (d.dq == "deep")].groupby("w")["ex"].mean().pipe(len),
                                               "windows_pos": (d[(d.h == 5) & (d.dq == "deep")].groupby("w")["ex"].mean() > 0).sum()})
    sp = {}
    for h in H:
        g = d[d.h == h]
        for k in ["depth", "age", "fc", "nl"]:
            sp[f"h{h}_{k}"] = stats.spearmanr(g[k], g["ex"], nan_policy="omit")[0]
    out["spearman"] = pd.Series(sp)
    out["depth_desc"] = d[d.h == 5][["depth", "age", "fc"]].describe()
    return out
