def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [1, 2, 3, 5, 7, 10]
    # normal drift per coin per horizon, non-overlapping grids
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
            vol = b["volume"]
            vr = vol / vol.shift(1).rolling(20, min_periods=10).mean()
            rng = (b["high"] - b["low"]) / b["close"]
            clpos = (b["close"] - b["low"]) / (b["high"] - b["low"])
            ca = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for i in range(n):
                if not ca.iloc[i] or not (z.iloc[i] >= 2):
                    continue
                d = {"coin": c, "win": w, "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                     "z": z.iloc[i], "vr": vr.iloc[i], "r1": r1.iloc[i], "clpos": clpos.iloc[i],
                     "day": str(pd.Timestamp(b["timestamp"].iloc[i]).date()), "fc": b["forecast"].iloc[i]}
                for h in H:
                    if i + h < n:
                        ret = cl.iloc[i + h] / cl.iloc[i] - 1
                        d[f"u{h}"] = -(ret - drift[(c, h)])
                        d[f"t{h}"] = -ret
                    else:
                        d[f"u{h}"] = np.nan; d[f"t{h}"] = np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {"n_events": len(df), "n_days": df["day"].nunique()}
    def tday(s, days):
        g = pd.DataFrame({"v": s - s.mean(), "d": days}).dropna().groupby("d")["v"].sum()
        G = len(g)
        if G < 3: return np.nan
        se = np.sqrt(g.pow(2).sum() * G / (G - 1)) / s.dropna().shape[0]
        return s.mean() / se
    hz = []
    for h in H:
        s = df[f"u{h}"]
        hz.append({"h": h, "n": s.notna().sum(), "mean_unusual": s.mean(), "median": s.median(),
                   "share_pos": (s > 0).mean(), "t_day": tday(s, df["day"]),
                   "mean_total": df[f"t{h}"].mean(),
                   "spearman_z": stats.spearmanr(df["z"], s, nan_policy="omit")[0],
                   "spearman_vr": stats.spearmanr(df["vr"], s, nan_policy="omit")[0]})
    out["by_horizon"] = pd.DataFrame(hz)
    out["by_coin_u3"] = df.groupby("coin")["u3"].agg(["count", "mean", "median"])
    out["by_year_u3"] = df.groupby("year")["u3"].agg(["count", "mean", "median"])
    df["vr_t"] = pd.qcut(df["vr"].rank(method="first"), 3, labels=["lowvol", "midvol", "highvol"])
    df["z_t"] = pd.qcut(df["z"].rank(method="first"), 3, labels=["z_low", "z_mid", "z_high"])
    df["cl_t"] = pd.qcut(df["clpos"].rank(method="first"), 2, labels=["close_low_in_range", "close_near_high"])
    agg = {f"u{h}": "mean" for h in [1, 3, 5, 10]}
    out["by_volume_tercile"] = df.groupby("vr_t").agg(n=("u3", "count"), vr=("vr", "mean"), **{k: (k, v) for k, v in agg.items()})
    out["by_z_tercile"] = df.groupby("z_t").agg(n=("u3", "count"), z=("z", "mean"), **{k: (k, v) for k, v in agg.items()})
    out["by_close_pos"] = df.groupby("cl_t").agg(n=("u3", "count"), **{k: (k, v) for k, v in agg.items()})
    out["vr_x_z_u3"] = df.groupby(["vr_t", "z_t"])["u3"].agg(["count", "mean"])
    out["forecast_nonzero_share"] = (df["fc"] != 0).mean()
    # u3 distribution: outliers
    out["u3_quantiles"] = df["u3"].quantile([0, .1, .25, .5, .75, .9, 1])
    out["u3_mean_drop_top2"] = df["u3"].sort_values().iloc[:-2].mean()
    return out
