def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            m = b["market_return"].astype(float)
            usual = m.abs().shift(1).rolling(30, min_periods=20).mean()
            own = c.pct_change()
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "ts": pd.to_datetime(b["timestamp"]), "m": m, "z": m / usual,
                               "own": own, "ownz": own / own.abs().shift(1).rolling(30, min_periods=20).mean(),
                               "mnext": m.shift(-1),
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "fc": b["forecast"].astype(float)})
            df["r1"] = c.shift(-1) / c - 1
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["day"] = d["ts"].dt.floor("D")
    drift = d.groupby("coin")["r1"].mean()
    d["x1"] = d["r1"] - d["coin"].map(drift)
    d = d[d["z"].notna() & d["x1"].notna()]
    def tday(sub, col="x1"):
        mean = sub[col].mean(); n = len(sub)
        dev = (sub[col] - mean).groupby(sub["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series({"mean": mean, "median": sub[col].median(), "t_day": mean / se, "n": n, "days": sub["day"].nunique()})
    out = {}
    ag = d[d.agit == "agitated"].copy()
    ag["zb"] = pd.cut(ag["z"], [-np.inf, -2.5, -1.5, -0.75, 0, 0.75, 1.5, 2.5, np.inf])
    out["agit_x1_by_z"] = ag.groupby("zb", observed=True).apply(tday)
    agf = ag[ag.z < 0].copy()
    agf["yr"] = agf["ts"].dt.year
    out["agit_fall_by_year"] = agf.groupby("yr").apply(tday)
    out["agit_fall_by_trend"] = agf.groupby("trend").apply(tday)
    out["agit_fall_by_coin"] = agf.groupby("coin").apply(tday)
    agf["rel"] = pd.qcut(agf["own"] - agf["m"], 3, labels=["fell_more", "mid", "fell_less"])
    out["agit_fall_by_own_vs_mkt"] = agf.groupby("rel", observed=True).apply(tday)
    # market itself next day after market fall, agitated coins' days
    out["agit_fall_market_next"] = tday(agf.dropna(subset=["mnext"]), "mnext")
    # forecast-weighted vs plain in agitated, forecast>0 bars
    fp = ag[ag.fc > 0]
    out["fc_pos_plain"] = tday(fp)
    out["fc_pos_weighted_mean"] = float((fp.x1 * fp.fc).sum() / fp.fc.sum())
    out["fc_pos_share_at_cap"] = float((fp.fc >= 19.99).mean())
    # all-regime: deep falls (z<-2.5) by agitation
    deep = d[d.z < -1.5]
    out["deep_by_agit"] = deep.groupby("agit").apply(tday)
    # rank correlation within agitated falls
    out["agit_fall_spearman_z_x1"] = float(agf[["z", "x1"]].corr("spearman").iloc[0, 1])
    return out
