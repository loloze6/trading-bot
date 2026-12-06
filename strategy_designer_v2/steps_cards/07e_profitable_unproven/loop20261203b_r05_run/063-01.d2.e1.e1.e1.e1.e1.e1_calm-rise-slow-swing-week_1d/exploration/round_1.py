def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]; days = data["days"]
    # coin mean daily return over all windows
    rows = []; book_days = []
    for c in bars:
        allret = []
        for w, b in bars[c].items():
            r = b["close"].pct_change()
            allret.append(r.dropna())
        mu = pd.concat(allret).mean()
        for w, b in bars[c].items():
            b = b.copy()
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["nret"] = b["close"].shift(-1) / b["close"] - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            b["bookr"] = b["postRebalance_total_value"].shift(-1) / b["postRebalance_total_value"] - 1
            b = b[b["inreg"]].dropna(subset=["nret"])
            for _, x in b.iterrows():
                rows.append((c, w, x["yr"], x["timestamp"], x["pos"], x["nret"], x["pos"] * x["nret"], x["pos"] * mu, x["bookr"]))
    df = pd.DataFrame(rows, columns=["coin", "w", "yr", "ts", "pos", "nret", "gain", "drift", "bookr"])
    out["overall"] = pd.Series({"coin_days": len(df), "mean_pos": df.pos.mean(), "share_in_pos": (df.pos.abs() > 1e-6).mean(),
        "mean_gain_bps": df.gain.mean() * 1e4, "drift_part_bps": df.drift.mean() * 1e4,
        "mean_bookr_bps": df.bookr.mean() * 1e4, "coin_ret_regime_bps": df.nret.mean() * 1e4,
        "t_gain": stats.ttest_1samp(df.gain, 0).statistic})
    g = df.groupby("coin")
    out["by_coin"] = pd.DataFrame({"n": g.size(), "gain_bps": g.gain.mean() * 1e4, "drift_bps": g.drift.mean() * 1e4,
        "coin_ret_bps": g.nret.mean() * 1e4, "sum_gain": g.gain.sum(), "mean_pos": g.pos.mean()})
    g = df.groupby("yr")
    out["by_year"] = pd.DataFrame({"n": g.size(), "gain_bps": g.gain.mean() * 1e4, "coin_ret_bps": g.nret.mean() * 1e4,
        "sum_gain": g.gain.sum(), "mean_pos": g.pos.mean()})
    g = df.groupby("w")
    out["by_window"] = pd.DataFrame({"n": g.size(), "sum_gain": g.gain.sum(), "coin_ret_bps": g.nret.mean() * 1e4})
    # timing: position quintile vs next-day return
    d2 = df[df.pos.abs() > 1e-6].copy()
    d2["q"] = pd.qcut(d2.pos.rank(method="first"), 4, labels=False)
    g = d2.groupby("q")
    out["pos_quartile_nextday"] = pd.DataFrame({"n": g.size(), "pos": g.pos.mean(), "nret_bps": g.nret.mean() * 1e4})
    out["flat_vs_in_nextday_bps"] = pd.Series({"flat": df[df.pos.abs() <= 1e-6].nret.mean() * 1e4,
                                               "in": d2.nret.mean() * 1e4,
                                               "n_flat": (df.pos.abs() <= 1e-6).sum()})
    # forward returns by forecast tercile in rising calm, several horizons, non-overlapping grid
    res = []
    for h in [3, 5, 10, 20]:
        recs = []
        for c in bars:
            for w, b in bars[c].items():
                b = b.reset_index(drop=True)
                idx = np.arange(0, len(b) - h, h)
                fr = b["close"].shift(-h) / b["close"] - 1
                for i in idx:
                    if b.loc[i, "regime_trend"] == "rising" and b.loc[i, "regime_agitation"] == "calm":
                        r5 = b["close"].iloc[i] / b["close"].iloc[max(i - 5, 0)] - 1
                        recs.append((b.loc[i, "forecast"], fr.iloc[i], r5))
        r = pd.DataFrame(recs, columns=["f", "fr", "r5"]).dropna()
        pos = r[r.f > 0]; zero = r[r.f <= 0]
        res.append({"h": h, "n_all": len(r), "mean_all": r.fr.mean(), "n_fpos": len(pos), "mean_fpos": pos.fr.mean(),
                    "mean_f0": zero.fr.mean(), "t_pos_minus_0": stats.ttest_ind(pos.fr, zero.fr, equal_var=False).statistic,
                    "corr_r5": r[["r5", "fr"]].corr().iloc[0, 1], "n_r5neg": (r.r5 < 0).sum(),
                    "mean_r5neg": r[r.r5 < 0].fr.mean(), "mean_r5pos": r[r.r5 > 0].fr.mean()})
    out["horizons"] = pd.DataFrame(res)
    return out
