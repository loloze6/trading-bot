def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            down = (c < c.shift(1)).astype(float)
            dv = v * down
            df = pd.DataFrame(index=np.arange(len(b)))
            df["coin"] = coin; df["win"] = w
            for p in [5, 10, 20]:
                df[f"lv{p}"] = (dv.rolling(p).sum() / v.rolling(p).sum()).values
                df[f"dd{p}"] = down.rolling(p).mean().values
            df["ret10"] = (c / c.shift(10) - 1).values
            df["year"] = pd.to_datetime(b["timestamp"]).dt.year.values
            df["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D").astype("int64").values
            df["rc"] = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            df["pos"] = np.arange(len(b))
            for h in [5, 10, 20]:
                df[f"f{h}"] = (c.shift(-h) / c - 1).values
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    res = {}
    for h in [5, 10, 20]:
        g = D[(D.pos % h == 0)].dropna(subset=[f"f{h}"])
        mu = g.groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(mu)
        res[f"usual_sd_h{h}"] = float(g.groupby("coin")[f"f{h}"].std().mean())
    tab = []
    for h in [5, 10, 20]:
        g = D[(D.pos % h == 0) & D.rc]
        for var in ["lv5", "lv10", "lv20", "dd10", "ret10"]:
            gg = g.dropna(subset=[var, f"x{h}"]).copy()
            z = (gg[var] - gg[var].mean()) / gg[var].std()
            gain = -z * gg[f"x{h}"]
            ds = gain.groupby(gg["day"]).sum()
            tday = ds.mean() / ds.std() * np.sqrt(len(ds))
            r = stats.pearsonr(gg[var], gg[f"x{h}"])[0]
            # short side only: above-median var, excess gain of short
            top = gg[gg[var] > gg[var].median()]
            sg = -top[f"x{h}"]
            sds = sg.groupby(top["day"]).sum()
            ts = sds.mean() / sds.std() * np.sqrt(len(sds))
            tab.append({"h": h, "var": var, "n": len(gg), "days": len(ds), "corr": r,
                        "t_day_graded": tday, "top_short_excess": sg.mean(), "top_short_t": ts,
                        "top_raw_f": top[f"f{h}"].mean()})
    res["level_vs_future_rc"] = pd.DataFrame(tab)
    # lv10 controlling for ret10 (partial), h10
    g = D[(D.pos % 10 == 0) & D.rc].dropna(subset=["lv10", "ret10", "x10"])
    X = np.column_stack([np.ones(len(g)), g.lv10, g.ret10])
    beta, *_ = np.linalg.lstsq(X, g.x10.values, rcond=None)
    resid = g.x10.values - X @ beta
    s2 = resid.var(ddof=3); cov = s2 * np.linalg.inv(X.T @ X)
    res["ols_x10_on_lv10_ret10"] = pd.DataFrame({"beta": beta, "t": beta / np.sqrt(np.diag(cov))}, index=["const", "lv10", "ret10"])
    res["corr_lv10_ret10"] = float(stats.pearsonr(g.lv10, g.ret10)[0])
    g = g.copy(); g["q"] = pd.qcut(g["lv10"], 4, labels=False)
    res["lv10_quart_h10"] = g.groupby("q").agg(n=("x10", "count"), excess=("x10", "mean"), raw=("f10", "mean"), lv=("lv10", "mean"))
    g["top"] = g["lv10"] > g["lv10"].median()
    res["lv10_h10_by_coin"] = g.groupby(["coin", "top"])["x10"].mean().unstack()
    res["lv10_h10_by_year"] = g.groupby(["year", "top"])["x10"].mean().unstack()
    res["lv10_h10_by_window"] = g.groupby(["win", "top"])["x10"].mean().unstack()
    return res
