def explore(data):
    import pandas as pd, numpy as np
    rows = []
    fc_all = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            inr = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            sub = b[inr]
            g = sub.iloc[::1]
            fc_all.append(sub["forecast"])
            rows.append({"coin": coin, "window": w, "bars": len(b), "in_regime": int(inr.sum()),
                         "fc_nonzero": int((sub["forecast"] != 0).sum()),
                         "fc_nunique": sub["forecast"].round(4).nunique(),
                         "fc_mean": sub["forecast"].mean(),
                         "ma_last_mean": sub["debug_info.components.ma_dist.last_history_value"].mean() if len(sub) else np.nan,
                         "ma_post_mean": sub["debug_info.components.ma_dist.post_pipeline_value"].mean() if len(sub) else np.nan,
                         "ma_post_nonzero": int((sub["debug_info.components.ma_dist.post_pipeline_value"].fillna(0) != 0).sum()),
                         "off_post_mean": sub["debug_info.components.offset.post_pipeline_value"].mean() if len(sub) else np.nan})
    df = pd.DataFrame(rows)
    fc = pd.concat(fc_all)
    percoin = df.groupby("coin")[["bars", "in_regime", "fc_nonzero", "ma_post_nonzero"]].sum()
    # recompute distance from 200-day SMA where possible (inside window only)
    dist = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"]
            sma = c.rolling(200).mean()
            d = (c / sma - 1)
            inr = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            dist.append(d[inr].dropna())
    dd = pd.concat(dist) if dist else pd.Series(dtype=float)
    return {"per window": df, "per coin": percoin,
            "forecast value counts in regime": fc.round(3).value_counts().head(10),
            "ma_dist raw last_history describe": pd.concat([data["bars"][c][w]["debug_info.components.ma_dist.last_history_value"] for c in data["bars"] for w in data["bars"][c]]).describe(),
            "pct distance below SMA200 in regime (within-window recompute)": dd.describe()}
