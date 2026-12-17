def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rawc = "debug_info.components.broken_low.last_history_value"
    H = [1, 3, 5, 10, 20]
    # drift per coin per horizon, non-overlapping
    drift = {}
    for c in bars:
        for h in H:
            rs = []
            for w, b in bars[c].items():
                cl = b["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
    rows = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            cl = b["close"].values
            fc = b["forecast"].values
            raw = b[rawc].values if rawc in b else np.full(len(b), np.nan)
            for i in range(0, len(b), 5):
                # first short bar in cell
                cell = range(i, min(i + 5, len(b)))
                j = next((k for k in cell if fc[k] < 0), None)
                if j is None:
                    continue
                d = {"coin": c, "win": w, "day": str(b["timestamp"].iloc[j])[:10],
                     "year": str(b["timestamp"].iloc[j])[:4], "fc": abs(fc[j]), "raw": raw[j],
                     "trend": b["regime_trend"].iloc[j], "agit": b["regime_agitation"].iloc[j],
                     "pos": j / len(b)}
                for h in H:
                    if j + h < len(b):
                        d[f"u{h}"] = -(cl[j + h] / cl[j] - 1 - drift[(c, h)])
                    else:
                        d[f"u{h}"] = np.nan
                # prior 5-day return
                d["prior5"] = cl[j] / cl[j - 5] - 1 if j >= 5 else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)

    def summ(g, col="u5"):
        x = g.dropna(subset=[col])
        if len(x) < 3:
            return pd.Series({"n": len(x), "mean%": np.nan, "t_day": np.nan})
        dv = (x[col] - x[col].mean()).groupby(x["day"]).sum()
        D = len(dv)
        se = np.sqrt((dv ** 2).sum() * D / max(D - 1, 1)) / len(x)
        return pd.Series({"n": len(x), "mean%": 100 * x[col].mean(), "t_day": x[col].mean() / se if se > 0 else np.nan})

    out = {}
    out["all_by_horizon"] = pd.DataFrame({f"u{h}": summ(df, f"u{h}") for h in H}).T
    out["by_coin"] = df.groupby("coin").apply(summ)
    out["by_window"] = df.groupby("win").apply(summ)
    out["by_trend"] = df.groupby("trend").apply(summ)
    out["by_agit"] = df.groupby("agit").apply(summ)
    out["by_trend_agit"] = df.groupby(["trend", "agit"]).apply(summ)
    df["rawq"] = pd.qcut(df["raw"].rank(method="first"), 4, labels=False)
    out["by_raw_quartile"] = df.groupby("rawq").apply(summ)
    out["raw_q_means"] = df.groupby("rawq")["raw"].describe()[["mean", "min", "max"]]
    df["fcq"] = pd.qcut(df["fc"].rank(method="first"), 4, labels=False)
    out["by_fc_quartile"] = df.groupby("fcq").apply(summ)
    df["pq"] = pd.qcut(df["prior5"].rank(method="first"), 4, labels=False)
    out["by_prior5_quartile"] = df.groupby("pq").apply(summ)
    out["prior5_q_mean"] = df.groupby("pq")["prior5"].mean()
    for h in [10, 20]:
        out[f"trend_agit_u{h}"] = df.groupby(["trend", "agit"]).apply(lambda g: summ(g, f"u{h}"))
    return out
