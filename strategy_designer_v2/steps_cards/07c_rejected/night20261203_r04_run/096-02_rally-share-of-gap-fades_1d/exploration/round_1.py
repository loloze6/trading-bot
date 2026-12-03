def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    col = "debug_info.components.gap_closed.last_history_value"
    rows = []
    drift = {}
    for coin, ws in data["bars"].items():
        allr = {h: [] for h in (1, 3, 5, 10, 20)}
        for w, b in ws.items():
            c = b["close"].values
            n = len(c)
            for h in allr:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        drift[coin] = {h: np.mean(v) if v else np.nan for h, v in allr.items()}
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            n = len(c)
            ts = pd.to_datetime(b["timestamp"])
            for i in range(0, n, 5):
                if b.loc[i, "regime_trend"] != "falling" or b.loc[i, "regime_agitation"] != "calm":
                    continue
                s = b.loc[i, col] if col in b else np.nan
                if pd.isna(s):
                    continue
                r = {"coin": coin, "win": w, "year": ts[i].year, "share": float(s)}
                for h in (1, 3, 5, 10, 20):
                    r[f"x{h}"] = (c[i + h] / c[i] - 1 - drift[coin][h]) if i + h < n else np.nan
                r["ret5"] = c[i + 5] / c[i] - 1 if i + 5 < n else np.nan
                r["mom10"] = c[i] / c[max(0, i - 10)] - 1 if i >= 10 else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {"n_cases": len(d)}
    d["q"] = pd.qcut(d["share"].rank(method="first"), 5, labels=False)
    out["by_share_quintile"] = d.groupby("q").agg(
        n=("x5", "count"), share=("share", "mean"),
        x1=("x1", "mean"), x3=("x3", "mean"), x5=("x5", "mean"),
        x10=("x10", "mean"), x20=("x20", "mean"), raw5=("ret5", "mean"))

    def sl(g, y):
        g = g.dropna(subset=[y, "share"])
        if len(g) < 10:
            return pd.Series({"n": len(g), "slope": np.nan, "t": np.nan, "mean": np.nan})
        r = stats.linregress(g["share"], g[y])
        return pd.Series({"n": len(g), "slope": r.slope, "t": r.slope / r.stderr, "mean": g[y].mean()})

    out["slope_by_horizon"] = pd.DataFrame({h: sl(d, f"x{h}") for h in (1, 3, 5, 10, 20)}).T
    out["slope5_by_coin"] = d.groupby("coin").apply(lambda g: sl(g, "x5"))
    out["slope5_by_year"] = d.groupby("year").apply(lambda g: sl(g, "x5"))
    out["slope5_by_window"] = d.groupby("win").apply(lambda g: sl(g, "x5"))
    d["mq"] = pd.qcut(d["mom10"].rank(method="first"), 3, labels=False)
    out["by_mom10_tercile"] = d.groupby("mq").agg(
        n=("x5", "count"), mom=("mom10", "mean"), share=("share", "mean"),
        x5=("x5", "mean"), x10=("x10", "mean"))
    out["share_by_mom_cross"] = d.groupby(["mq", "q"])["x5"].agg(["count", "mean"])
    return out
