def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            o = b["open"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            r1 = c.pct_change()
            nxt = c.shift(-1) / c - 1
            nxt3 = c.shift(-3) / c - 1
            sd20 = r1.rolling(20, min_periods=15).std()
            d = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "ts": pd.to_datetime(b["timestamp"]),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "r1": r1, "z1": r1 / sd20,
                "r5p": c.shift(1) / c.shift(6) - 1,
                "r5": c / c.shift(5) - 1,
                "z5": (c / c.shift(5) - 1) / (sd20 * np.sqrt(5)),
                "r20": c / c.shift(20) - 1,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "rng": (h - l) / c / sd20,
                "uwick": (h - np.maximum(o, c)) / (h - l).replace(0, np.nan),
                "dist_hi20": c / h.rolling(20).max() - 1,
                "volz": b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean(),
                "nxt": nxt, "nxt3": nxt3,
                "pos_alloc": b["postRebalance_current_allocation"],
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = D["nxt"].mean()
    D["ex"] = D["nxt"] - drift
    FA = D[(D.trend == "falling") & (D.agit == "agitated")].dropna(subset=["nxt"]).copy()
    FC = D[(D.trend == "falling") & (D.agit == "calm")].dropna(subset=["nxt"]).copy()
    out = {}
    out["counts"] = pd.Series({"all": len(D), "FA": len(FA), "FC": len(FC), "drift_1d": drift,
                               "FA_mean_ex": FA.ex.mean(), "FA_t": stats.ttest_1samp(FA.ex, 0).statistic})
    out["FA_by_coin"] = FA.groupby("coin")["ex"].agg(["count", "mean"])
    feats = ["r1", "z1", "r5p", "r5", "z5", "r20", "clv", "rng", "uwick", "dist_hi20", "volz"]
    res = {}
    for f in feats:
        x = FA.dropna(subset=[f])
        rho, p = stats.spearmanr(x[f], x["ex"])
        q = pd.qcut(x[f].rank(method="first"), 5, labels=False)
        g = x.groupby(q)["ex"].mean()
        y = FC.dropna(subset=[f])
        rhoc, pc = stats.spearmanr(y[f], y["ex"]) if len(y) > 20 else (np.nan, np.nan)
        res[f] = {"n": len(x), "rho": rho, "p": p, "q1": g.iloc[0], "q5": g.iloc[-1], "rho_FC": rhoc, "p_FC": pc}
    out["FA_feature_spearman_next1"] = pd.DataFrame(res).T
    res3 = {}
    for f in feats:
        x = FA[FA.pos % 3 == 0].dropna(subset=[f, "nxt3"])
        rho, p = stats.spearmanr(x[f], x["nxt3"])
        res3[f] = {"n": len(x), "rho": rho, "p": p}
    out["FA_feature_spearman_next3_nonoverlap"] = pd.DataFrame(res3).T
    FA["wd"] = FA.ts.dt.weekday
    out["FA_weekday"] = FA.groupby("wd")["ex"].agg(["count", "mean", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))])
    FA["yr"] = FA.ts.dt.year
    out["FA_year"] = FA.groupby("yr")["ex"].agg(["count", "mean"])
    up = FA[FA.r1 > 0]
    out["FA_upday_z1_quint"] = up.groupby(pd.qcut(up.z1, 5))["ex"].agg(["count", "mean"]).reset_index(drop=True)
    return out
