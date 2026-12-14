def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(c[1:] / c[:-1] - 1)
        drift = np.nanmean(np.concatenate(allr))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float); op = b["open"].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=20).std()
            z = r / sd
            clv = (c - lo) / (hi - lo).replace(0, np.nan)
            r5 = c / c.shift(5) - 1
            fa = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            n = len(b)
            for h in (1, 2, 3, 5):
                fwd = c.shift(-h) / c - 1
                df = pd.DataFrame({"coin": coin, "win": w, "h": h, "z": z, "clv": clv, "r5": r5,
                                   "ex": fwd - drift * h, "raw": fwd, "fa": fa, "pos": np.arange(n),
                                   "day": b["timestamp"].astype(str).str[:10]})
                df = df[df.pos % h == 0]
                rows.append(df)
    d = pd.concat(rows).dropna(subset=["z", "ex"])
    d = d[d.fa]

    def ct(s, col="ex"):
        if len(s) < 3:
            return pd.Series({"n": len(s), "mean": s[col].mean() if len(s) else np.nan, "t_day": np.nan, "days": s.day.nunique()})
        m = s[col].mean()
        dev = (s[col] - m).groupby(s.day).sum()
        K = len(dev)
        se = np.sqrt((dev ** 2).sum() * K / max(K - 1, 1)) / len(s)
        return pd.Series({"n": len(s), "mean": m, "t_day": m / se if se > 0 else np.nan, "days": K})

    out = {}
    # rises: by close location, short-direction excess (negated)
    for h in (1, 2, 3):
        u = d[(d.h == h) & (d.z > 0)].copy()
        u["short_ex"] = -u.ex
        u["clvb"] = pd.cut(u.clv, [-0.01, 0.33, 0.67, 1.01])
        out[f"rise_h{h}_by_closeloc_shortex"] = u.groupby("clvb", observed=True).apply(lambda s: ct(s, "short_ex")).round(4)
        u["zq"] = pd.qcut(u.z, 3, labels=["low", "mid", "high"])
        out[f"rise_h{h}_by_ztercile_shortex"] = u.groupby("zq", observed=True).apply(lambda s: ct(s, "short_ex")).round(4)
        u["r5b"] = pd.cut(u.r5, [-9, -0.05, 0, 9])
        out[f"rise_h{h}_by_prior5d_shortex"] = u.groupby("r5b", observed=True).apply(lambda s: ct(s, "short_ex")).round(4)
    # falls: small falls continuation? short-direction
    for h in (1, 2, 3, 5):
        f = d[(d.h == h) & (d.z < 0)].copy()
        f["short_ex"] = -f.ex
        f["zb"] = pd.cut(f.z, [-99, -1, -0.5, 0])
        out[f"fall_h{h}_by_z_shortex"] = f.groupby("zb", observed=True).apply(lambda s: ct(s, "short_ex")).round(4)
    # all fa days, raw next-day mean and excess, and rise days by window
    a = d[d.h == 1]
    out["fa_h1_all_days"] = ct(a).round(4)
    out["fa_h1_all_days_raw"] = ct(a, "raw").round(4)
    u = d[(d.h == 1) & (d.z > 0)].copy(); u["short_ex"] = -u.ex
    out["rise_h1_by_window_shortex"] = u.groupby("win").apply(lambda s: ct(s, "short_ex")).round(4)
    return out
