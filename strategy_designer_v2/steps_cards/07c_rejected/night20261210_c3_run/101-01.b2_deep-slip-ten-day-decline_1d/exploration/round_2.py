def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [3, 5, 10, 20]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            hi = c.rolling(20, min_periods=20).max()
            vol = c.pct_change().rolling(30, min_periods=30).std()
            slip = (c - hi) / hi / vol
            ts = pd.to_datetime(b["timestamp"])
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "year": ts.dt.year, "dkey": ts.dt.floor("D"),
                              "slip": slip.values, "rc": rc.values, "fc": b["forecast"].astype(float).values,
                              "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values})
            for h in H:
                d[f"r{h}"] = (c.shift(-h) / c - 1).values
            rows.append(d)
    df = pd.concat(rows, ignore_index=True)
    out = {}
    drift = {}
    for h in H:
        g = df[df["pos"] % h == 0]
        drift[h] = g.groupby("coin")[f"r{h}"].mean()
    def tday(gg, col="u"):
        s = gg.groupby("dkey")[col].sum()
        n = len(s)
        if n < 3: return np.nan
        return gg[col].mean() / (np.sqrt((s - s.mean() * 0).pow(2).sum() - (gg[col].mean()**2) * 0) / len(gg)) if False else s.sum() / np.sqrt(((s - s.mean())**2).sum() * n / (n - 1)) if n > 1 else np.nan
    edges = [-100, -4, -2.5, -1.5, -0.5, -1e-9, 1e-9]
    labs = ["a<-4", "b-4..-2.5", "c-2.5..-1.5", "d-1.5..-0.5", "e-0.5..0", "f_at_high"]
    res = []
    for h in H:
        try:
            g = df[(df["pos"] % h == 0) & df["rc"] & df["slip"].notna() & df[f"r{h}"].notna()].copy()
            g["u"] = g[f"r{h}"] - g["coin"].map(drift[h])
            g["bin"] = pd.cut(g["slip"], edges, labels=labs)
            for bn, gg in g.groupby("bin", observed=True):
                res.append({"h": h, "bin": bn, "n": len(gg), "mean_tot": gg[f"r{h}"].mean(),
                            "mean_unusual": gg["u"].mean(), "t_u_day": tday(gg)})
            sl = g[g["slip"] < 0]
            if len(sl) > 5:
                r = stats.linregress(sl["slip"], sl["u"])
                res.append({"h": h, "bin": "slope_u_on_slip", "n": len(sl), "mean_tot": r.slope,
                            "mean_unusual": r.rvalue, "t_u_day": r.slope / r.stderr})
        except Exception as e:
            res.append({"h": h, "bin": "err " + str(e)[:40]})
    out["rc_by_depth_horizon"] = pd.DataFrame(res)
    h = 10
    try:
        g = df[(df["pos"] % h == 0) & df["rc"] & (df["slip"] < 0) & df["r10"].notna()].copy()
        g["u"] = g["r10"] - g["coin"].map(drift[h])
        g["deep"] = np.where(g["slip"] < g["slip"].quantile(1/3), "deep", "shallow")
        out["rc_coin_10d"] = g.groupby(["coin", "deep"])["u"].agg(["count", "mean"]).unstack()
        out["rc_year_10d"] = g.groupby(["year", "deep"])["u"].agg(["count", "mean"]).unstack()
    except Exception as e:
        out["coin_err"] = str(e)[:80]
    try:
        g2 = df[(df["pos"] % h == 0) & (df["slip"] < 0) & df["r10"].notna()].copy()
        g2["u"] = g2["r10"] - g2["coin"].map(drift[h])
        g2["deep"] = np.where(g2["slip"] < -2.5, "deep", "shallow")
        out["all_regimes_10d"] = g2.groupby(["trend", "agit", "deep"])["u"].agg(["count", "mean"]).unstack()
    except Exception as e:
        out["reg_err"] = str(e)[:80]
    try:
        g3 = df[(df["pos"] % h == 0) & df["rc"] & (df["fc"] < 0) & df["r10"].notna()].copy()
        g3["u"] = g3["r10"] - g3["coin"].map(drift[h])
        rk = g3["fc"].abs().rank(method="first", pct=True)
        g3["q"] = np.where(rk <= 1/3, "1small", np.where(rk <= 2/3, "2mid", "3large"))
        out["rc_fc_terciles_10d"] = g3.groupby("q")["u"].agg(["count", "mean", "std"])
        out["rc_fc_terciles_10d_total"] = g3.groupby("q")["r10"].agg(["mean"])
    except Exception as e:
        out["fc_err"] = str(e)[:80]
    # rising calm: at a new high vs slipped, 10d total and drift
    out["rc_share_bars"] = float(df["rc"].mean())
    out["drift10_by_coin"] = drift[10]
    return out
