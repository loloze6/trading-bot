def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [3, 5, 10, 20]
    # normal drift and usual move per coin per horizon (non-overlapping grid)
    drift = {}; usual = {}
    for c in bars:
        for h in H:
            rs = []
            for w, df in bars[c].items():
                cl = df["close"].values
                for i in range(0, len(cl) - h, h):
                    rs.append(cl[i + h] / cl[i] - 1)
            drift[(c, h)] = np.mean(rs) if rs else np.nan
            usual[(c, h)] = np.std(rs, ddof=1) if len(rs) > 1 else np.nan
    rows = []
    for c in bars:
        for w, df in bars[c].items():
            df = df.reset_index(drop=True)
            f = df["forecast"].fillna(0).values
            cl = df["close"].values
            raw = df.get("debug_info.components.break.last_history_value")
            raw = raw.values if raw is not None else np.full(len(df), np.nan)
            n = len(df)
            for g in range(0, n, 10):
                idx = [i for i in range(g, min(g + 10, n)) if f[i] <= -2]
                if not idx:
                    continue
                i = idx[0]
                r = {"coin": c, "window": w, "i": i, "size": -f[i], "raw": raw[i],
                     "trend": df["regime_trend"].iloc[i], "year": pd.Timestamp(df["timestamp"].iloc[i]).year,
                     "day": str(df["timestamp"].iloc[i])[:10],
                     "ret5back": cl[i] / cl[i - 5] - 1 if i >= 5 else np.nan}
                for h in H:
                    if i + h < n:
                        r[f"u{h}"] = -((cl[i + h] / cl[i] - 1) - drift[(c, h)])
                        r[f"s{h}"] = r[f"u{h}"] / usual[(c, h)]
                    else:
                        r[f"u{h}"] = np.nan; r[f"s{h}"] = np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    def summ(x, col="u10"):
        x = x.dropna(subset=[col])
        if len(x) < 3:
            return pd.Series({"n": len(x), "mean": x[col].mean() if len(x) else np.nan, "t": np.nan, "share_pos": np.nan})
        dd = x.groupby("day")[col].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) * 1.0
        # mean per case, t on day sums scaled
        return pd.Series({"n": len(x), "days": len(dd), "mean": x[col].mean(),
                          "t": t, "share_pos": (x[col] > 0).mean()})
    out = {}
    out["by_horizon"] = pd.DataFrame({h: summ(d, f"u{h}") for h in H}).T
    out["strength_by_horizon"] = pd.DataFrame({h: summ(d, f"s{h}") for h in H}).T
    out["by_coin"] = d.groupby("coin").apply(summ)
    out["by_trend"] = d.groupby("trend").apply(summ)
    out["by_year"] = d.groupby("year").apply(summ)
    d["size_q"] = pd.qcut(d["size"].rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    out["by_size_quartile"] = d.groupby("size_q").apply(summ)
    d["raw_q"] = pd.qcut(d["raw"].rank(method="first"), 4, labels=["q1", "q2", "q3", "q4"])
    out["by_raw_quartile"] = d.groupby("raw_q").apply(summ)
    d["back_sign"] = np.where(d["ret5back"] < 0, "fell_5d", "rose_5d")
    out["by_prior_5d"] = d.groupby("back_sign").apply(summ)
    out["trend_x_horizon20"] = d.groupby("trend").apply(lambda x: summ(x, "u20"))
    out["n_cases"] = len(d)
    return out
