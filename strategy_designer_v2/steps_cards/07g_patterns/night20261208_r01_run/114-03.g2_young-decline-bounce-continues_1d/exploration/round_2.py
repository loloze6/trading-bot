def explore(data):
    import pandas as pd, numpy as np
    H = 10
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float).values
            n = len(c)
            tr = b["regime_trend"].astype(str).values
            ag = b["regime_agitation"].astype(str).values
            col = "debug_info.components.fall_age.last_history_value"
            fa = pd.to_numeric(b[col], errors="coerce").values if col in b.columns else np.full(n, np.nan)
            if col not in b.columns and "debug_info.components" in b.columns:
                def g(x):
                    try:
                        return float(x["fall_age"]["last_history_value"])
                    except Exception:
                        return np.nan
                fa = b["debug_info.components"].apply(g).values
            for off in range(H):
                for i in range(off, n - H, H):
                    if tr[i] != "falling":
                        continue
                    rows.append(dict(coin=coin, w=w, off=off, i=i, fwd=c[i + H] / c[i] - 1,
                                     agit=ag[i], age=-fa[i] if not np.isnan(fa[i]) else np.nan,
                                     r10p=c[i] / c[i - 10] - 1 if i >= 10 else np.nan,
                                     r20p=c[i] / c[i - 20] - 1 if i >= 20 else np.nan))
    d = pd.DataFrame(rows)
    # drift per coin: all bars, grid offset 0, all regimes
    dr = {}
    for coin, ws in data["bars"].items():
        v = []
        for w, b in ws.items():
            c = b["close"].astype(float).values
            v += [c[i + H] / c[i] - 1 for i in range(0, len(c) - H, H)]
        dr[coin] = np.mean(v)
    d["ex"] = d["fwd"] - d["coin"].map(dr)
    out = {}
    out["age_missing_share"] = float(d["age"].isna().mean())
    d["age_b"] = pd.cut(d["age"], [0, 30, 45, 60, 80, 100, 121])
    def summ(g):
        x = g["ex"].dropna()
        return pd.Series(dict(n_per_offset=len(x) / H, mean=x.mean(), t_offset0_equiv=x.mean() / (x.std() / np.sqrt(len(x) / H)) if len(x) > 20 else np.nan))
    out["age_by_agit_alloffsets"] = d.groupby(["agit", "age_b"]).apply(summ)
    # slope of ex on age per offset, per agitation
    res = []
    for a in ["calm", "agitated"]:
        for off in range(H):
            x = d[(d.agit == a) & (d.off == off)].dropna(subset=["age", "ex"])
            if len(x) > 10:
                s = np.polyfit(x["age"], x["ex"], 1)[0]
                res.append(dict(agit=a, off=off, n=len(x), slope_per_10d=s * 10))
    R = pd.DataFrame(res)
    out["slope_age_by_offset"] = R.groupby("agit")["slope_per_10d"].agg(["mean", "min", "max", lambda s: (s < 0).mean()])
    # per coin, calm, old vs young
    dc = d[d.agit == "calm"].copy()
    dc["old"] = dc["age"] > 45
    out["calm_old_minus_young_by_coin"] = dc.groupby(["coin", "old"])["ex"].agg(["mean", "count"]).unstack()
    # by window halves
    dc["wnum"] = dc["w"].str[1:].astype(int)
    dc["half"] = np.where(dc["wnum"] <= 12, "w1-12", "w13-18")
    out["calm_old_young_by_half"] = dc.groupby(["half", "old"])["ex"].agg(["mean", "count"]).unstack()
    # rebound give-back: within calm, r10 sign x old
    dc["r10pos"] = dc["r10p"] > 0
    out["calm_age_x_r10sign"] = dc.groupby(["old", "r10pos"])["ex"].agg(["mean", "count"]).unstack()
    # graded: correlation of ex with age*1 in calm, and with r20
    out["calm_corr"] = dc[["ex", "age", "r10p", "r20p"]].corr()["ex"]
    da = d[d.agit == "agitated"]
    out["agit_corr"] = da[["ex", "age", "r10p", "r20p"]].corr()["ex"]
    return out
