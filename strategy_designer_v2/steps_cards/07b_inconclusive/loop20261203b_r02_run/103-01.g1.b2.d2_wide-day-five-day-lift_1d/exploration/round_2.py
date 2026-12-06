def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    COL = "debug_info.components.wide_day.last_history_value"
    hs = [1, 3, 5, 10, 15]
    drift = {}
    for coin, ws in bars.items():
        for h in hs:
            rr = []
            for w, df in ws.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - h, h)
                if len(idx):
                    rr += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rr) if rr else np.nan
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            c = df["close"].values
            o = df["open"].values
            hi_ = df["high"].values; lo_ = df["low"].values
            rng = hi_ - lo_
            mr = pd.Series(rng).rolling(20, min_periods=20).mean().values
            rm_rec = df[COL].values if COL in df.columns else np.full(len(df), np.nan)
            reg = ((df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")).values
            ts = pd.to_datetime(df["timestamp"])
            for i in range(len(df)):
                if not reg[i]:
                    continue
                r = {"coin": coin, "w": w, "pos": i, "year": ts.iloc[i].year,
                     "rm": rng[i] / mr[i] - 1 if (mr[i] == mr[i] and mr[i] > 0) else np.nan,
                     "rmrec": rm_rec[i], "dayret": c[i] / o[i] - 1,
                     "clv": (c[i] - lo_[i]) / rng[i] if rng[i] > 0 else np.nan,
                     "ret20": c[i] / c[i - 20] - 1 if i >= 20 else np.nan,
                     "fc": df["forecast"].iloc[i], "day": ts.iloc[i].floor("D")}
                for h in hs:
                    r[f"x{h}"] = (c[i + h] / c[i] - 1 - drift[(coin, h)]) if i + h < len(c) else np.nan
                rows.append(r)
    d = pd.DataFrame(rows)
    out = {}
    out["n_regime_bars"] = len(d)
    out["n_with_rec"] = int(d["rmrec"].notna().sum())
    out["corr_rm_rec"] = float(d[["rm", "rmrec"]].dropna().corr().iloc[0, 1]) if d["rmrec"].notna().sum() > 5 else np.nan
    res = []
    for h in hs:
        g = d[(d["pos"] % h == 0)].dropna(subset=["rm", f"x{h}"])
        p = g.groupby("day")[["rm", f"x{h}"]].mean()
        s = stats.linregress(p["rm"], p[f"x{h}"])
        hi = g[g.rm > 0][f"x{h}"]; lo = g[g.rm <= 0][f"x{h}"]
        res.append({"h": h, "days": len(p), "slope": s.slope, "t": s.slope / s.stderr,
                    "wide_mean": hi.mean(), "narrow_mean": lo.mean(),
                    "welch_t": stats.ttest_ind(hi, lo, equal_var=False).statistic})
    out["by_horizon"] = pd.DataFrame(res)
    g5 = d[d.pos % 5 == 0].dropna(subset=["rm", "x5"]).copy()
    g5["q"] = pd.qcut(g5["rm"], 5, labels=False)
    out["quintile_rm_x5"] = g5.groupby("q").agg(n=("x5", "size"), rm=("rm", "mean"), x5=("x5", "mean"),
                                                 x5_med=("x5", "median"), t=("x5", lambda s: s.mean() / (s.std() / np.sqrt(len(s)))))
    def sl(g, col="x5"):
        g = g.dropna(subset=["rm", col])
        if len(g) < 10:
            return pd.Series({"n": len(g), "slope": np.nan, "t": np.nan, "mean_x": np.nan})
        s = stats.linregress(g["rm"], g[col])
        return pd.Series({"n": len(g), "slope": s.slope, "t": s.slope / s.stderr, "mean_x": g[col].mean()})
    out["by_coin"] = g5.groupby("coin").apply(sl)
    out["by_window"] = g5.groupby("w").apply(sl)
    out["by_year"] = g5.groupby("year").apply(sl)
    g5["updown"] = np.where(g5.dayret > 0, "up", "down")
    out["by_daydir"] = g5.groupby("updown").apply(sl)
    g5["clvb"] = pd.cut(g5["clv"], [-0.01, 0.33, 0.67, 1.01], labels=["lowclose", "midclose", "highclose"])
    out["by_closeloc"] = g5.groupby("clvb").apply(sl)
    g5["r20"] = np.where(g5.ret20 > 0, "r20up", "r20down")
    out["by_20d"] = g5.groupby("r20").apply(sl)
    g10 = d[d.pos % 10 == 0].copy()
    g10["updown"] = np.where(g10.dayret > 0, "up", "down")
    out["by_daydir_h10"] = g10.groupby("updown").apply(lambda g: sl(g, "x10"))
    g10["q"] = pd.qcut(g10["rm"], 5, labels=False)
    out["quintile_rm_x10"] = g10.dropna(subset=["x10"]).groupby("q").agg(n=("x10", "size"), rm=("rm", "mean"), x10=("x10", "mean"))
    return out
