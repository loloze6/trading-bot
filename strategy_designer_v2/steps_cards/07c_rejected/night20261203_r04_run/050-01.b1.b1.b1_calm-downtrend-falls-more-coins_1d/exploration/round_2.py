def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd30 = r1.rolling(30, min_periods=20).std()
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "fc": b["forecast"].astype(float),
                               "fc_comp": pd.to_numeric(b.get("debug_info.components.scaled_fall.last_history_value"), errors="coerce"),
                               "fall_calm": (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm"),
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            for p in [3, 7, 14]:
                df[f"s{p}"] = (c / c.shift(p) - 1) / (sd30 * np.sqrt(p))
            for h in [2, 3, 5, 7, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    drift = {}
    for h in [2, 3, 5, 7, 10]:
        g = A[A["pos"] % h == 0].dropna(subset=[f"f{h}"])
        drift[h] = g.groupby("coin")[f"f{h}"].mean()
        A[f"u{h}"] = -(A[f"f{h}"] - A["coin"].map(drift[h]))  # short-signed
    F = A[A["fall_calm"]].copy()
    out = {}
    def tclust(g, col):
        s = g.groupby("day")[col].apply(lambda x: (x).sum())
        cnt = g.groupby("day")[col].size()
        m = g[col].mean()
        dev = g.groupby("day")[col].apply(lambda x: (x - m).sum())
        D = len(dev); n = len(g)
        se = np.sqrt((dev**2).sum() * D/(D-1)) / n if D > 1 else np.nan
        return m / se, D
    # large vs rest, all grid offsets averaged, horizons
    res = []
    for h in [2, 3, 5, 7, 10]:
        for thr_name, mask in [("s7<=-1", F["s7"] <= -1), ("s7>-1", F["s7"] > -1)]:
            ms, ts, ns = [], [], []
            for off in range(h):
                g = F[mask & ((F["pos"] - off) % h == 0)].dropna(subset=[f"u{h}"])
                if len(g) > 3:
                    t, D = tclust(g, f"u{h}")
                    ms.append(g[f"u{h}"].mean()); ts.append(t); ns.append(len(g))
            res.append({"h": h, "group": thr_name, "mean_over_offsets": np.mean(ms),
                        "t_mean_over_offsets": np.mean(ts), "min_t": np.min(ts), "n_avg": np.mean(ns)})
    out["short-signed unusual, falling calm, large fall vs rest, offsets"] = pd.DataFrame(res)
    # difference large minus rest, h5, all bars (overlapping) by year
    g = F.dropna(subset=["u5", "s7"]).copy()
    g["large"] = g["s7"] <= -1
    out["h5 short-signed by year, large vs rest (overlapping, info)"] = g.groupby(["year", "large"])["u5"].agg(["count", "mean"]).unstack()
    # grade within large falls: s7 bins, overlapping counted but grid offset 0
    gg = F[(F["pos"] % 5 == 0)].dropna(subset=["u5", "s7"])
    lf = gg[gg["s7"] <= -0.5]
    out["h5 grade: spearman s7 vs short-signed u5 among s7<=-0.5"] = pd.Series({"n": len(lf),
        "rho": stats.spearmanr(lf["s7"], lf["u5"])[0], "p": stats.spearmanr(lf["s7"], lf["u5"])[1]})
    # other lookbacks for the scaled fall, h5 grid 0, large vs rest welch
    res = []
    for p in [3, 7, 14]:
        g = gg.dropna(subset=[f"s{p}"])
        a = g[g[f"s{p}"] <= -1]["u5"]; b2 = g[g[f"s{p}"] > -1]["u5"]
        res.append({"lookback": p, "n_large": len(a), "mean_large": a.mean(), "n_rest": len(b2),
                    "mean_rest": b2.mean(), "welch_t_large_minus_rest": stats.ttest_ind(a, b2, equal_var=False)[0]})
    out["h5 short-signed: large vs rest by lookback"] = pd.DataFrame(res)
    # active forecast cases vs my s7 large
    act = F[(F["fc"] < 0) & (F["pos"] % 5 == 0)].dropna(subset=["u5"])
    out["active fc<0 grid h5"] = pd.Series({"n": len(act), "mean": act["u5"].mean(),
        "share_s7_le_-1": (act["s7"] <= -1).mean(), "corr_fc_s7": act["fc"].corr(act["s7"])})
    out["active fc<0 grid h5 by window"] = act.groupby("win")["u5"].agg(["count", "mean"])
    return out
