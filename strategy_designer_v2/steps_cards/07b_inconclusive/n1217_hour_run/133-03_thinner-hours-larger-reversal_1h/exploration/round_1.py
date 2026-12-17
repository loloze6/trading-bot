def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r4 = c / c.shift(4) - 1
            sc = r4.abs().rolling(720, min_periods=200).mean()
            plain = -r4 / sc
            raw = b["debug_info.components.quiet_rev.last_history_value"].astype(float)
            ratio = raw / plain
            ts = pd.to_datetime(b["timestamp"])
            for h in (4, 8, 24):
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"coin": coin, "w": w, "h": h, "fwd": fwd.iloc[idx].values,
                                  "plain": plain.iloc[idx].values, "raw": raw.iloc[idx].values,
                                  "ratio": ratio.iloc[idx].values, "hour": ts.iloc[idx].dt.hour.values,
                                  "year": ts.iloc[idx].dt.year.values,
                                  "trend": b["regime_trend"].iloc[idx].values,
                                  "agit": b["regime_agitation"].iloc[idx].values})
                rows.append(d)
    df = pd.concat(rows)
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    df = df.replace([np.inf, -np.inf], np.nan).dropna(subset=["ex", "plain"])

    def sl(g, x="plain"):
        g = g.dropna(subset=[x])
        if len(g) < 30: return pd.Series({"n": len(g), "slope_bp": np.nan, "t": np.nan})
        r = stats.linregress(g[x], g["ex"])
        return pd.Series({"n": len(g), "slope_bp": r.slope * 1e4, "t": r.slope / r.stderr})

    out = {}
    out["by_horizon_plain"] = df.groupby("h").apply(sl)
    out["by_horizon_raw"] = df.groupby("h").apply(lambda g: sl(g, "raw"))
    d8 = df[df.h == 8].copy()
    d8 = d8[d8["ratio"].notna() & (d8["ratio"] > 0)]
    d8["quiet_q"] = pd.qcut(d8["ratio"], 4, labels=["busiest", "q2", "q3", "quietest"])
    out["h8_slope_by_quietness"] = d8.groupby("quiet_q").apply(sl)
    out["h8_ratio_by_quietness"] = d8.groupby("quiet_q")["ratio"].mean()
    d8a = df[df.h == 8]
    out["h8_by_hourblock"] = d8a.groupby(d8a["hour"] // 4).apply(sl)
    out["h8_by_coin"] = d8a.groupby("coin").apply(sl)
    out["h8_by_year"] = d8a.groupby("year").apply(sl)
    out["h8_by_trend"] = d8a.groupby("trend").apply(sl)
    out["h8_by_agit"] = d8a.groupby("agit").apply(sl)
    d8b = d8a.copy()
    d8b["side"] = np.where(d8b["plain"] > 0, "after_fall", "after_rise")
    out["h8_by_side"] = d8b.groupby("side").apply(sl)
    d8b["size_q"] = pd.qcut(d8b["plain"].abs(), 5, labels=False)
    d8b["sig"] = np.sign(d8b["plain"]) * d8b["ex"]
    out["h8_signed_rev_by_size_q"] = d8b.groupby("size_q")["sig"].agg(["count", "mean", lambda s: s.mean() / s.std() * np.sqrt(len(s))])
    for h in (4, 24):
        dh = df[df.h == h].copy()
        dh = dh[dh["ratio"].notna() & (dh["ratio"] > 0)]
        dh["quiet_q"] = pd.qcut(dh["ratio"], 4, labels=["busiest", "q2", "q3", "quietest"])
        out[f"h{h}_slope_by_quietness"] = dh.groupby("quiet_q").apply(sl)
    return out
