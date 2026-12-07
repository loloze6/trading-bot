def explore(data):
    import numpy as np, pandas as pd
    rows = []
    sit_rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std(ddof=1)
            minr = r.rolling(5).min()
            fall = (-minr) / sd
            prevhigh = c.shift(1).rolling(5).max()
            reclaim = c > prevhigh
            ra = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            sit_any = (fall >= 2) & reclaim
            sit = sit_any & ra
            fc = pd.to_numeric(b["forecast"], errors="coerce").fillna(0)
            rows.append({"coin": coin, "window": w, "bars": len(b),
                         "rising_agit_bars": int(ra.sum()),
                         "fall>=2_bars": int((fall >= 2).sum()),
                         "fall>=2_in_RA": int(((fall >= 2) & ra).sum()),
                         "situation_all_regimes": int(sit_any.sum()),
                         "situation_in_RA": int(sit.sum()),
                         "trending_slot_bars": int((b["regime"] == "trending").sum()),
                         "forecast_pos_bars": int((fc > 0).sum()),
                         "trend_unknown_share": float((b["regime_trend"] == "unknown").mean()),
                         "agit_unknown_share": float((b["regime_agitation"] == "unknown").mean())})
            # outcome of situation bars (all regimes and RA), 5-bar forward
            fwd = c.shift(-5) / c - 1
            dist = (c / prevhigh - 1)
            for i in np.where(sit_any.values)[0]:
                if not np.isnan(fwd.iloc[i]):
                    sit_rows.append({"coin": coin, "ra": bool(ra.iloc[i]),
                                     "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                                     "fwd5": fwd.iloc[i], "dist": dist.iloc[i],
                                     "year": pd.Timestamp(b["timestamp"].iloc[i]).year})
    df = pd.DataFrame(rows)
    per_coin = df.groupby("coin").sum(numeric_only=True).drop(columns=["trend_unknown_share", "agit_unknown_share"])
    per_win = df.groupby("window").sum(numeric_only=True)[["bars", "rising_agit_bars", "situation_all_regimes", "situation_in_RA", "forecast_pos_bars"]]
    s = pd.DataFrame(sit_rows)
    s["box"] = s["trend"] + " " + s["agit"]
    by_box = s.groupby("box")["fwd5"].agg(["count", "mean", "std"])
    by_year = s.groupby("year").agg(n=("fwd5", "count"), n_ra=("ra", "sum"))
    unk = df.groupby("coin")[["trend_unknown_share", "agit_unknown_share"]].mean()
    # rough: situation bars in RA where forecast was zero
    return {"per_coin": per_coin, "per_window": per_win, "situation_by_regime": by_box,
            "situation_by_year": by_year, "unknown_shares": unk,
            "total_bars": int(df["bars"].sum()), "total_RA_bars": int(df["rising_agit_bars"].sum())}
