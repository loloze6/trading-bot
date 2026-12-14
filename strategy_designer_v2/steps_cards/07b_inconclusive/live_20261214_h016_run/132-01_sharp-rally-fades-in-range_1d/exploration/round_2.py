def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 2, 3, 5]
    drift = {}
    for c, ws in bars.items():
        for h in H:
            r = []
            for w, b in ws.items():
                cl = b["close"].values
                idx = np.arange(0, len(cl) - h, h)
                r.extend(cl[idx + h] / cl[idx] - 1)
            drift[(c, h)] = np.mean(r) if r else np.nan
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"]
            r1 = cl.pct_change()
            sd = r1.rolling(20, min_periods=15).std()
            z = r1 / sd
            vr = b["volume"] / b["volume"].shift(1).rolling(20, min_periods=10).mean()
            ca = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for i in range(n):
                if not ca.iloc[i] or not (z.iloc[i] > 0):
                    continue
                ts = pd.Timestamp(b["timestamp"].iloc[i])
                d = {"coin": c, "year": ts.year, "z": z.iloc[i], "vr": vr.iloc[i],
                     "day": str(ts.date()), "pos": i}
                for h in H:
                    if i + h < n:
                        d[f"u{h}"] = -(cl.iloc[i + h] / cl.iloc[i] - 1 - drift[(c, h)])
                    else:
                        d[f"u{h}"] = np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    def tday(s, days):
        m = s.notna()
        s = s[m]; days = days[m]
        g = pd.DataFrame({"v": s - s.mean(), "d": days}).groupby("d")["v"].sum()
        G = len(g)
        if G < 3: return np.nan
        se = np.sqrt(g.pow(2).sum() * G / (G - 1)) / len(s)
        return s.mean() / se
    out = {"n_up_days_in_regime": len(df)}
    res = []
    for lo, hi in [(0, 1), (1, 1.5), (1.5, 2), (2, 99), (1.5, 99), (1, 99)]:
        sub = df[(df["z"] >= lo) & (df["z"] < hi)]
        for h in H:
            res.append({"z_band": f"{lo}-{hi}", "h": h, "n": sub[f"u{h}"].notna().sum(),
                        "mean_u": sub[f"u{h}"].mean(), "t_day": tday(sub[f"u{h}"], sub["day"])})
    out["by_z_band"] = pd.DataFrame(res)
    s15 = df[df["z"] >= 1.5].copy()
    vres = []
    for h in H:
        vres.append({"h": h, "n": s15[f"u{h}"].notna().sum(),
                     "spearman_vr": stats.spearmanr(s15["vr"], s15[f"u{h}"], nan_policy="omit")[0],
                     "spearman_z": stats.spearmanr(s15["z"], s15[f"u{h}"], nan_policy="omit")[0],
                     "spearman_z_x_vr": stats.spearmanr(s15["z"] * s15["vr"], s15[f"u{h}"], nan_policy="omit")[0]})
    out["z_ge_1.5_grading"] = pd.DataFrame(vres)
    s15["vr_h"] = pd.qcut(s15["vr"].rank(method="first"), 2, labels=["vol_below_median", "vol_above_median"])
    out["z_ge_1.5_by_volume_half"] = s15.groupby("vr_h")[[f"u{h}" for h in H]].agg(["count", "mean"])
    hv = s15[s15["vr_h"] == "vol_above_median"]
    out["t_day_high_volume_half"] = pd.Series({f"u{h}": tday(hv[f"u{h}"], hv["day"]) for h in H})
    out["z_ge_1.5_by_coin_u3"] = s15.groupby("coin")["u3"].agg(["count", "mean"])
    return out
