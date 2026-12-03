def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    col = "debug_info.components.drop.last_history_value"
    rows = []
    # coin mean returns per horizon over all windows (non-overlapping)
    H = [3, 5, 10, 15]
    means = {}
    for c, ws in bars.items():
        for h in H:
            r = []
            for w, b in ws.items():
                cl = b["close"].values
                for i in range(0, len(cl) - h, h):
                    r.append(cl[i + h] / cl[i] - 1)
            means[(c, h)] = np.mean(r) if r else np.nan
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            yr = pd.to_datetime(b["timestamp"]).dt.year.values
            # recompute drop: (max close 5 incl today - close) / mean range 20
            rng = (b["high"] - b["low"]).rolling(20).mean().values
            mx = pd.Series(cl).rolling(5).max().values
            dropc = (mx - cl) / rng
            for h in H:
                for i in range(0, len(cl) - h, h):
                    if b.loc[i, "regime_trend"] != "rising" or b.loc[i, "regime_agitation"] != "agitated":
                        continue
                    d = b.loc[i, col] if col in b.columns else np.nan
                    if pd.isna(d):
                        d = dropc[i]
                    if pd.isna(d):
                        continue
                    ex = cl[i + h] / cl[i] - 1 - means[(c, h)]
                    rows.append(dict(coin=c, win=w, year=yr[i], h=h, drop=float(d), ex=ex,
                                     ret5=cl[i] / cl[i - 5] - 1 if i >= 5 else np.nan))
    df = pd.DataFrame(rows)
    out = {}
    def reg(g):
        if len(g) < 8 or g["drop"].std() == 0:
            return pd.Series(dict(n=len(g), slope=np.nan, t=np.nan, mean_ex=g["ex"].mean()))
        r = stats.linregress(g["drop"], g["ex"])
        return pd.Series(dict(n=len(g), slope=r.slope, t=r.slope / r.stderr, mean_ex=g["ex"].mean()))
    out["by_horizon"] = df.groupby("h").apply(reg)
    d10 = df[df.h == 10].copy()
    out["h10_by_coin"] = d10.groupby("coin").apply(reg)
    out["h10_by_year"] = d10.groupby("year").apply(reg)
    out["h10_by_window"] = d10.groupby("win").apply(reg)
    for h in H:
        g = df[df.h == h].copy()
        g["bin"] = pd.qcut(g["drop"].rank(method="first"), 4, labels=["q1low", "q2", "q3", "q4high"])
        out[f"h{h}_quartiles"] = g.groupby("bin")["ex"].agg(["count", "mean", "median",
                                lambda x: x.mean() / x.std() * np.sqrt(len(x))])
    d10["zero"] = d10["drop"] <= 0
    out["h10_zero_vs_pos"] = d10.groupby("zero")["ex"].agg(["count", "mean"])
    pos = d10[d10["drop"] > 0]
    out["h10_pos_only_reg"] = reg(pos)
    # excluding extreme ex outliers
    q = d10["ex"].quantile([0.02, 0.98])
    trim = d10[(d10.ex > q.iloc[0]) & (d10.ex < q.iloc[1])]
    out["h10_trimmed_reg"] = reg(trim)
    out["h10_rank_spearman"] = pd.Series(stats.spearmanr(d10["drop"], d10["ex"])[:2], index=["rho", "p"])
    return out
