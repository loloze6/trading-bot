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
            df = pd.DataFrame({"coin": coin, "win": w})
            for p in [5, 10, 20]:
                df[f"lv{p}"] = dv.rolling(p).sum() / v.rolling(p).sum()
                df[f"dd{p}"] = down.rolling(p).mean()
            df["sh10_30"] = df["lv10"] - (dv.shift(10).rolling(30).sum() / v.shift(10).rolling(30).sum())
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
        res[f"coin_usual_sd_h{h}_mean"] = float(g.groupby("coin")[f"f{h}"].std().mean())
    tab = []
    for h in [5, 10, 20]:
        g = D[(D.pos % h == 0) & D.rc]
        for var in ["lv5", "lv10", "lv20", "sh10_30", "dd10", "dd20"]:
            gg = g.dropna(subset=[var, f"x{h}"]).copy()
            z = (gg[var] - gg[var].mean()) / gg[var].std()
            gain = -z * gg[f"x{h}"]  # short graded by level: positive = idea works
            daysum = gain.groupby(gg["day"]).sum()
            tday = daysum.mean() / daysum.std() * np.sqrt(len(daysum)) if len(daysum) > 2 else np.nan
            r, _ = stats.pearsonr(gg[var], gg[f"x{h}"])
            tab.append({"h": h, "var": var, "n": len(gg), "days": len(daysum), "corr": r, "t_day_short": tday})
    res["level_vs_future_rc"] = pd.DataFrame(tab)
    for h in [10, 20]:
        g = D[(D.pos % h == 0) & D.rc].dropna(subset=["lv10", f"x{h}", f"f{h}"]).copy()
        g["q"] = pd.qcut(g["lv10"], 4, labels=False)
        res[f"lv10_quart_h{h}"] = g.groupby("q").agg(n=(f"x{h}", "count"), excess=(f"x{h}", "mean"), raw=(f"f{h}", "mean"), lv=("lv10", "mean"))
        g["top"] = g["lv10"] > g["lv10"].median()
        res[f"lv10_tophalf_minus_bottom_by_coin_h{h}"] = g.groupby(["coin", "top"])[f"x{h}"].mean().unstack()
        res[f"lv10_tophalf_minus_bottom_by_year_h{h}"] = g.groupby(["year", "top"])[f"x{h}"].mean().unstack()
    # all regimes: lv10 at h10
    g = D[(D.pos % 10 == 0)].dropna(subset=["lv10", "x10"])
    g = g.assign(reg=np.where(g.rc, "rc", "other"))
    res["lv10_h10_corr_rc_vs_other"] = g.groupby("reg").apply(lambda s: pd.Series({"n": len(s), "corr": stats.pearsonr(s.lv10, s.x10)[0]}))
    return res
