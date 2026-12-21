def explore(data):
    import numpy as np, pandas as pd
    H = 10
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            vol = r.rolling(20, min_periods=20).std()
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "ts": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "z1": r / vol,
                               "s2": (c / c.shift(2) - 1) / (vol * np.sqrt(2)),
                               "s5": (c / c.shift(5) - 1) / (vol * np.sqrt(5)),
                               "s10": (c / c.shift(10) - 1) / (vol * np.sqrt(10)),
                               "fwd": c.shift(-H) / c - 1,
                               "r1f": c.shift(-1) / c - 1,
                               "reg": b["regime_trend"].astype(str).values + " " + b["regime_agitation"].astype(str).values,
                               "alloc": b["postRebalance_current_allocation"].astype(float).values})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    G = A[(A["pos"] % H == 0) & A["fwd"].notna()].copy()
    drift = G.groupby("coin")["fwd"].mean()
    usual = G.groupby("coin")["fwd"].std()
    G["ex"] = G["fwd"] - G["coin"].map(drift)
    G["exn"] = G["ex"] / G["coin"].map(usual)

    def ct(v, ts):
        d = pd.Series(v.values - v.mean(), index=ts.values).groupby(level=0).sum()
        se = np.sqrt((d ** 2).sum()) / len(v)
        return v.mean() / se if se > 0 else np.nan

    out = {}
    # graded: slope of normalised excess on past z-returns, by regime, clustered t on (x - mean)*y
    res = {}
    for reg, s in G.groupby("reg"):
        for x in ["s2", "s5", "s10"]:
            ss = s.dropna(subset=[x, "exn"])
            if len(ss) < 30: continue
            xx = ss[x] - ss[x].mean()
            prod = xx * ss["exn"]
            slope = prod.sum() / (xx ** 2).sum()
            res[(reg, x)] = {"n": len(ss), "days": ss["ts"].nunique(), "slope": slope,
                             "corr": np.corrcoef(ss[x], ss["exn"])[0, 1], "t_clust": ct(prod, ss["ts"])}
    out["graded_past_z_on_next10_exn"] = pd.DataFrame(res).T.round(3)
    # calm regimes: bins of s5, mean ex
    for reg in ["falling calm", "rising calm", "choppy agitated"]:
        s = G[(G["reg"] == reg)].dropna(subset=["s5"]).copy()
        s["b"] = pd.qcut(s["s5"], 4, duplicates="drop")
        out["s5_quartiles_" + reg] = s.groupby("b", observed=True)["ex"].agg(["count", "mean"]).round(4)
    # weekday: per-day cross-coin mean of next-day... use r1f on bar = return of following day; weekday of following day
    A["wd_next"] = (A["ts"] + pd.Timedelta(days=1)).dt.weekday
    A["yr"] = (A["ts"] + pd.Timedelta(days=1)).dt.year
    d = A.dropna(subset=["r1f"]).groupby(["ts", "wd_next"])["r1f"].mean().reset_index()
    g = d.groupby("wd_next")["r1f"]
    out["weekday_daymean_t"] = pd.DataFrame({"days": g.size(), "mean": g.mean(), "t": g.mean() / (g.std() / np.sqrt(g.size()))}).round(4)
    sat = A.dropna(subset=["r1f"]).copy()
    sat["issat"] = sat["wd_next"] == 5
    dd = sat.groupby(["ts", "issat", "yr"])["r1f"].mean().reset_index()
    out["sat_minus_other_by_year"] = dd.groupby(["yr", "issat"])["r1f"].mean().unstack().round(4)
    dr = sat.groupby(["ts", "issat", "reg"])["r1f"].mean().reset_index()
    gg = dr.groupby(["reg", "issat"])["r1f"]
    out["sat_by_regime"] = pd.DataFrame({"days": gg.size(), "mean": gg.mean(), "t": gg.mean() / (gg.std() / np.sqrt(gg.size()))}).round(4)
    # book: largest daily gains/losses and what preceded
    D = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            y = x.copy(); y["coin"] = coin; y["win"] = w; D.append(y)
    D = pd.concat(D, ignore_index=True)
    bd = D.groupby("day")["book_return"].mean().dropna()
    bd = bd[bd != 0]
    out["book_days_nonzero"] = pd.Series({"n": len(bd), "mean": bd.mean(), "top10_sum": bd.nlargest(10).sum(),
                                          "bottom10_sum": bd.nsmallest(10).sum(), "total_sum": bd.sum()})
    return out
