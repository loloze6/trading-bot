def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 2, 3, 5, 7, 10]
    rows = []
    drift = {}
    usual = {}
    for coin, ws in bars.items():
        for h in H:
            rs = []
            for w, b in ws.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
            usual[(coin, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            r = c.pct_change()
            sd = r.rolling(20).std()
            z = r / sd.shift(1)
            z0 = r / sd
            vr = v / v.shift(1).rolling(20).mean()
            year = pd.to_datetime(b["timestamp"]).dt.year
            for i in range(len(b)):
                if not (z.iloc[i] >= 2 or z0.iloc[i] >= 2):
                    continue
                d = {"coin": coin, "win": w, "pos": i, "year": year.iloc[i],
                     "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                     "z": z.iloc[i], "vr": vr.iloc[i], "day": i,
                     "ts": str(b["timestamp"].iloc[i])[:10]}
                for h in H:
                    if i + h < len(b):
                        tot = -(c.iloc[i + h] / c.iloc[i] - 1)
                        d[f"tot{h}"] = tot
                        d[f"unu{h}"] = tot + drift[(coin, h)]
                        d[f"str{h}"] = d[f"unu{h}"] / usual[(coin, h)]
                    else:
                        d[f"tot{h}"] = np.nan; d[f"unu{h}"] = np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    df["ca"] = (df.trend == "choppy") & (df.agit == "agitated")
    out = {}
    def summ(sub, h):
        s = sub.dropna(subset=[f"unu{h}"]).copy()
        s["cell"] = s["pos"] // h
        s = s.groupby(["coin", "win", "cell"]).first().reset_index()
        g = s.groupby("ts")[f"unu{h}"].sum()
        n = len(s)
        m = s[f"unu{h}"].mean()
        t = g.mean() / (g.std(ddof=1) / np.sqrt(len(g))) if len(g) > 2 else np.nan
        return pd.Series({"n": n, "days": len(g), "mean_unusual": m, "t_day": t,
                          "mean_total": s[f"tot{h}"].mean(), "hit": (s[f"unu{h}"] > 0).mean()})
    sets = {"choppy_agitated": df[df.ca], "choppy_any": df[df.trend == "choppy"],
            "agitated_any": df[df.agit == "agitated"], "all": df}
    tab = []
    for k, s in sets.items():
        for h in H:
            r = summ(s, h); r["set"] = k; r["h"] = h; tab.append(r)
    out["by_set_horizon"] = pd.DataFrame(tab)
    ca = df[df.ca].dropna(subset=["unu3"])
    out["ca_by_coin_h3"] = ca.groupby("coin")["unu3"].agg(["count", "mean", "median"])
    out["ca_by_year_h3"] = ca.groupby("year")["unu3"].agg(["count", "mean", "median"])
    ca = ca.copy()
    ca["vq"] = pd.qcut(ca["vr"], 3, labels=["light", "mid", "heavy"])
    ca["zq"] = pd.qcut(ca["z"], 3, labels=["small", "mid", "large"])
    agg = {f"unu{h}": "mean" for h in [1, 3, 5, 10]}
    out["ca_by_volume_tercile"] = ca.groupby("vq").agg({**agg, "vr": "median", "z": "count"})
    out["ca_by_z_tercile"] = ca.groupby("zq").agg({**agg, "z": "median", "vr": "count"})
    out["ca_corr"] = pd.Series({
        "spearman_vr_unu3": stats.spearmanr(ca.vr, ca.unu3, nan_policy="omit")[0],
        "spearman_z_unu3": stats.spearmanr(ca.z, ca.unu3, nan_policy="omit")[0],
        "spearman_vr_unu5": stats.spearmanr(ca.vr, ca.unu5, nan_policy="omit")[0],
        "median_unu3": ca.unu3.median(), "top2_share_of_sum": ca.unu3.nlargest(2).sum() / ca.unu3.sum()})
    return out
