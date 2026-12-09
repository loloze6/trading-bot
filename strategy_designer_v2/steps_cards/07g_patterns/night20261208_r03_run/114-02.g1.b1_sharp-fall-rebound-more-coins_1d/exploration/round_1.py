def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            nxt = c.shift(-1) / c - 1
            sd = r.rolling(20, min_periods=15).std()
            z = r / sd
            r5 = c / c.shift(5) - 1
            vol = b["volume"].astype(float)
            df = pd.DataFrame({
                "coin": coin, "w": w, "ts": ts, "r": r, "nxt": nxt, "z": z,
                "z5": r5 / (sd * np.sqrt(5)), "sd": sd,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "vol": vol, "fc": b["forecast"].astype(float),
                "alloc": b["postRebalance_current_allocation"].astype(float)})
            df["dom"] = ts.dt.day
            df["dim"] = ts.dt.days_in_month
            df["wd"] = ts.dt.weekday
            df["vrel"] = np.log(vol / vol.rolling(28, min_periods=14).median())
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["day"] = d["ts"].dt.floor("D")
    mu = d.groupby("coin")["nxt"].transform("mean")
    d["ex"] = d["nxt"] - mu
    mur = d.groupby("coin")["r"].transform("mean")
    d["rex"] = d["r"] - mur
    d["reg"] = d["trend"].astype(str) + " " + d["agit"].astype(str)

    def tday(sub, col="ex"):
        s = sub.dropna(subset=[col]).groupby("day")[col].mean()
        if len(s) < 3:
            return pd.Series({"mean_bps": np.nan, "t": np.nan, "days": len(s)})
        return pd.Series({"mean_bps": s.mean() * 1e4, "t": s.mean() / (s.std() / np.sqrt(len(s))), "days": len(s), "n": sub[col].notna().sum()})

    out = {}
    d["zb"] = pd.cut(d["z"], [-np.inf, -2, -1, -0.3, 0.3, 1, 2, np.inf])
    out["next_ex_by_z_all"] = d.groupby("zb", observed=True).apply(tday)
    out["next_ex_by_z_regime"] = d.groupby(["reg", "zb"], observed=True).apply(tday).unstack("zb")["t"] if True else None
    out["next_ex_by_z_regime_bps"] = d.groupby(["reg", "zb"], observed=True).apply(tday).unstack("zb")["mean_bps"]
    # turn of month: the day's own return
    d["tom"] = np.where(d["dom"] == d["dim"], "last", np.where(d["dom"] <= 3, "first3", np.where(d["dom"] <= 7, "d4_7", "other")))
    out["day_ret_by_tom"] = d.groupby("tom").apply(lambda s: tday(s, "rex"))
    out["day_ret_by_tom_regime_t"] = d.groupby(["reg", "tom"]).apply(lambda s: tday(s, "rex")).unstack("tom")["t"]
    out["vrel_by_tom"] = d.groupby("tom").apply(lambda s: tday(s, "vrel"))
    out["day_ret_by_weekday"] = d.groupby("wd").apply(lambda s: tday(s, "rex"))
    out["next_ex_by_regime"] = d.groupby("reg").apply(tday)
    d["z5b"] = pd.cut(d["z5"], [-np.inf, -1.5, -0.5, 0.5, 1.5, np.inf])
    out["next_ex_by_z5_regime_t"] = d.groupby(["reg", "z5b"], observed=True).apply(tday).unstack("z5b")["t"]
    d["vb"] = pd.qcut(d["vrel"], 5)
    out["next_ex_by_volrel"] = d.groupby("vb", observed=True).apply(tday)
    # book position gain by z bucket in regime
    ra = d[d["reg"] == "rising agitated"]
    ra = ra.assign(gain=ra["alloc"] * ra["nxt"])
    out["ra_gain_by_z"] = ra.groupby("zb", observed=True).apply(lambda s: tday(s, "gain"))
    return out
