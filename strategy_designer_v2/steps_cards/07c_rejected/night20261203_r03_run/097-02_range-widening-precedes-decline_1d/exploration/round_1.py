def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    usual = {}
    H = [1, 3, 5, 10]
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            c = b["close"].values
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                allr[h] += list(c[idx + h] / c[idx] - 1)
        drift[coin] = {h: np.mean(allr[h]) if allr[h] else np.nan for h in H}
        usual[coin] = {h: np.std(allr[h]) if allr[h] else np.nan for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            rng = ((b["high"] - b["low"]) / b["close"])
            r10 = rng.rolling(10).mean()
            ret5 = b["close"].pct_change(5)
            ret10 = b["close"].pct_change(10)
            raw = b.get("debug_info.components.range_widening.last_history_value")
            n = len(b)
            for i in range(n):
                rc = (b.loc[i, "regime_trend"] == "rising") and (b.loc[i, "regime_agitation"] == "calm")
                if not rc:
                    continue
                d = {"coin": coin, "w": w, "pos": i, "year": pd.Timestamp(b.loc[i, "timestamp"]).year,
                     "raw": raw.iloc[i] if raw is not None else np.nan, "fc": b.loc[i, "forecast"],
                     "past5": ret5.iloc[i], "past10": ret10.iloc[i],
                     "dayret": c[i] / c[i - 1] - 1 if i > 0 else np.nan,
                     "r10": r10.iloc[i], "day": str(pd.Timestamp(b.loc[i, "timestamp"]).date())}
                for h in H:
                    d[f"g{h}"] = (i % h == 0)
                    d[f"x{h}"] = (c[i + h] / c[i] - 1 - drift[coin][h]) if i + h < n else np.nan
                    d[f"t{h}"] = (c[i + h] / c[i] - 1) if i + h < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    out["n_rc_bars_by_coin"] = df.groupby("coin").size()
    out["raw_missing_share"] = float(df["raw"].isna().mean())
    def tstat(x):
        x = x.dropna()
        return pd.Series({"n": len(x), "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})
    # gradient by quintile of raw, per horizon (grid)
    res = []
    for h in H:
        s = df[df[f"g{h}"]].dropna(subset=["raw", f"x{h}"]).copy()
        s["q"] = pd.qcut(s["raw"], 5, labels=False)
        for q, g in s.groupby("q"):
            t = tstat(g[f"x{h}"])
            res.append({"h": h, "q": q, "raw_mean": g["raw"].mean(), **t.to_dict()})
    out["excess_by_raw_quintile_h"] = pd.DataFrame(res)
    # spearman of raw vs fwd excess per horizon
    sp = []
    for h in H:
        s = df[df[f"g{h}"]].dropna(subset=["raw", f"x{h}"])
        r, p = stats.spearmanr(s["raw"], s[f"x{h}"])
        sp.append({"h": h, "n": len(s), "rho": r, "p": p})
    out["spearman_raw_fwd"] = pd.DataFrame(sp)
    # widening with sign of past 5d return
    s = df[df["g5"] & (df["raw"] > 0)].dropna(subset=["x5", "past5"]).copy()
    s["past_dir"] = np.where(s["past5"] < 0, "down", "up")
    out["widening_by_past5_dir_x5"] = s.groupby("past_dir")["x5"].apply(tstat).unstack()
    s2 = df[df["g5"]].dropna(subset=["x5", "past5"]).copy()
    s2["pq"] = pd.qcut(s2["past5"], 5, labels=False)
    out["all_rc_by_past5_quintile_x5"] = s2.groupby("pq").apply(lambda g: pd.Series({"past5": g["past5"].mean(), **tstat(g["x5"]).to_dict()}))
    out["widening_x5_by_coin"] = s.groupby("coin")["x5"].apply(tstat).unstack()
    out["widening_x5_by_year"] = s.groupby("year")["x5"].apply(tstat).unstack()
    out["widening_x5_by_window"] = s.groupby("w")["x5"].apply(tstat).unstack()
    out["usual5"] = pd.Series({k: v[5] for k, v in usual.items()})
    out["drift5"] = pd.Series({k: v[5] for k, v in drift.items()})
    return out
