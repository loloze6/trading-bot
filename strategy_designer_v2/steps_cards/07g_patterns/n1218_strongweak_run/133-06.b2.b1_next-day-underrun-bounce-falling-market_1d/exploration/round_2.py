def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            oth = [pd.to_numeric(b[f"other_close_{k}"], errors="coerce").pct_change()
                   for k in range(1, 12) if f"other_close_{k}" in b.columns]
            om = pd.concat(oth, axis=1).mean(axis=1)
            omv = om.rolling(60, min_periods=20).std()
            vol = r.rolling(30, min_periods=15).std()
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "w": w, "day": ts.dt.floor("D"), "year": ts.dt.year,
                "r": r, "om": om, "omz": om / omv, "gap": r - om, "vol": vol,
                "nxt": c.shift(-1) / c - 1, "nxt2": c.shift(-2) / c - 1,
                "pos": b["postRebalance_current_allocation"].astype(float),
                "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                "pi": np.arange(len(b)),
            })
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    d["ex"] = d["nxt"] - d.groupby("coin")["nxt"].transform("mean")
    d["ex2"] = d["nxt2"] - d.groupby("coin")["nxt2"].transform("mean")
    d["exs"] = d["ex"] / d["vol"]
    d = d.dropna(subset=["om", "ex", "omz", "vol"])

    def tday(s, col="ex"):
        g = d.loc[s.index].groupby("day")[col].sum()
        m = d.loc[s.index, col]
        return pd.Series({"mean_bps": m.mean() * 1e4, "n": len(m), "days": len(g),
                          "t_days": g.mean() / (g.std() / np.sqrt(len(g)))})
    out = {}
    d["mzq"] = pd.qcut(d["omz"], 10, labels=False)
    out["by_mkt_z_decile"] = d.groupby("mzq").apply(lambda x: tday(x))
    out["by_mkt_z_decile_volscaled_ex"] = d.groupby("mzq").apply(lambda x: tday(x, "exs"))
    g2 = d[d["pi"] % 2 == 0].dropna(subset=["ex2"])
    out["ex2_by_mkt_z_decile_grid2"] = g2.groupby("mzq").apply(lambda x: tday(x, "ex2") if True else None)
    low = d[d["mzq"] <= 1]
    out["mkt_low20_by_agit"] = low.groupby("agit").apply(lambda x: tday(x))
    out["mkt_low20_by_trend"] = low.groupby("trend").apply(lambda x: tday(x))
    out["mkt_low20_by_year"] = low.groupby("year").apply(lambda x: tday(x))
    low["gq3"] = pd.qcut(low["gap"], 3, labels=False)
    out["mkt_low20_by_gap_tercile"] = low.groupby("gq3").apply(lambda x: tday(x))
    # graded: correlation of -omz with ex on down days, t over days
    dn = d[d["om"] < 0].copy()
    dn["prod"] = (-dn["omz"]) * dn["ex"]
    out["down_days_corr_negomz_ex"] = float(np.corrcoef(-dn["omz"], dn["ex"])[0, 1])
    out["down_days_corr_neggap_ex"] = float(np.corrcoef(-dn["gap"], dn["ex"])[0, 1])
    # high market up days -> next day
    hi = d[d["mzq"] >= 8]
    out["mkt_top20_by_agit"] = hi.groupby("agit").apply(lambda x: tday(x))
    # book in position by mkt decile
    out["book_pos_share_by_mzq"] = d.groupby("mzq")["pos"].apply(lambda s: (s.abs() > 0).mean())
    return out
