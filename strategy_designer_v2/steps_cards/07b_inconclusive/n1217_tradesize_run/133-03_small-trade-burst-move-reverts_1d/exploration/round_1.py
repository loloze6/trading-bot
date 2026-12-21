def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}

    def coin_mean(df_by_w, h):
        rs = []
        for w, b in df_by_w.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - h, h)
            rs.extend(c[idx + h] / c[idx] - 1)
        rs = np.array(rs)
        return np.nanmean(rs), np.nanstd(rs)

    rows = []
    for coin, wd in bars.items():
        means = {h: coin_mean(wd, h) for h in (1, 2, 3, 5, 10)}
        for w, b in wd.items():
            b = b.reset_index(drop=True)
            f = b["forecast"].fillna(0).values
            c = b["close"].values
            tc = b["trade_count"].values if "trade_count" in b else np.full(len(b), np.nan)
            vol = b["volume"].values
            n = len(b)
            fprev = np.r_[0, f[:-1]]
            sig = (np.abs(f) - np.abs(np.where(np.sign(fprev) == np.sign(f), fprev, 0)) >= 2) & (f != 0)
            ts = pd.to_datetime(b["timestamp"])
            dayret = np.r_[np.nan, c[1:] / c[:-1] - 1]
            # 2-bar grid cell selection (plan's cases)
            cell = np.arange(n) // 2
            taken = set()
            for t in range(n):
                if not sig[t] or cell[t] in taken:
                    continue
                taken.add(cell[t])
                r = {"coin": coin, "window": w, "day": ts[t].normalize(), "year": ts[t].year,
                     "f": f[t], "absf": abs(f[t]), "side": "long" if f[t] > 0 else "short",
                     "trend": b["regime_trend"].iloc[t], "agit": b["regime_agitation"].iloc[t],
                     "dayret": dayret[t]}
                for h in (1, 2, 3, 5, 10):
                    if t + h < n:
                        r[f"x{h}"] = np.sign(f[t]) * (c[t + h] / c[t] - 1 - means[h][0])
                        r[f"s{h}"] = r[f"x{h}"] / means[h][1]
                    else:
                        r[f"x{h}"] = np.nan
                        r[f"s{h}"] = np.nan
                rows.append(r)
    d = pd.DataFrame(rows)

    def tstat(g, col="x2"):
        g = g.dropna(subset=[col])
        if len(g) < 5:
            return pd.Series({"n": len(g), "mean%": np.nan, "t": np.nan, "days": 0})
        m = g[col].mean()
        dev = (g[col] - m).groupby(g["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / len(g)
        return pd.Series({"n": len(g), "mean%": 100 * m, "t": m / se if se > 0 else np.nan, "days": g["day"].nunique()})

    out["all_by_horizon"] = pd.DataFrame({f"h{h}": tstat(d, f"x{h}") for h in (1, 2, 3, 5, 10)}).T
    out["by_side"] = d.groupby("side").apply(tstat)
    out["by_coin"] = d.groupby("coin").apply(tstat)
    out["by_window"] = d.groupby("window").apply(tstat)
    out["by_trend"] = d.groupby("trend").apply(tstat)
    out["by_agit"] = d.groupby("agit").apply(tstat)
    out["by_trend_agit"] = d.groupby(["trend", "agit"]).apply(tstat)
    d["fq"] = pd.qcut(d["absf"], 4, labels=False, duplicates="drop")
    out["by_absf_quartile"] = d.groupby("fq").apply(tstat)
    d["mq"] = pd.qcut(d["dayret"].abs(), 4, labels=False, duplicates="drop")
    out["by_daymove_quartile"] = d.groupby("mq").apply(tstat)
    out["by_side_h5"] = d.groupby("side").apply(lambda g: tstat(g, "x5"))
    out["by_agit_h5"] = d.groupby("agit").apply(lambda g: tstat(g, "x5"))
    out["corr_absf_x2"] = float(d[["absf", "x2"]].dropna().corr().iloc[0, 1])
    out["mean_strength_s2"] = float(d["s2"].mean())
    return out
