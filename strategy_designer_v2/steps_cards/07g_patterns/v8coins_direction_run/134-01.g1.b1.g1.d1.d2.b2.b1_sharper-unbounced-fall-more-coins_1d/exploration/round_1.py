def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    allret = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=20).std()
            z = r1 / sd.shift(1)
            n = len(b)
            fwd20 = c.shift(-20) / c - 1
            fwd5 = c.shift(-5) / c - 1
            fwd10 = c.shift(-10) / c - 1
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(n),
                "z": z, "zlag2": z.shift(2), "slide2": c / c.shift(2) - 1,
                "slide2z": (c / c.shift(2) - 1) / sd.shift(3),
                "ret5": c / c.shift(5) - 1, "ret20": c / c.shift(20) - 1,
                "ret20z": (c / c.shift(20) - 1) / (sd * np.sqrt(20)),
                "sd": sd,
                "fwd20": fwd20, "fwd10": fwd10, "fwd5": fwd5,
                "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                "alloc": b["postRebalance_current_allocation"].astype(float).values,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday.values,
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values,
            })
            g20 = (np.arange(n) % 20 == 0)
            df["g20"] = g20
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    # coin drift over 20 bars, non-overlapping
    G = D[D.g20 & D.fwd20.notna()]
    drift = G.groupby("coin").fwd20.mean()
    usd = G.groupby("coin").fwd20.std()
    D["ex20"] = D.fwd20 - D.coin.map(drift)
    D["str20"] = D.ex20 / D.coin.map(usd)
    G = D[D.g20 & D.fwd20.notna()].copy()
    def tday(s, days):
        x = pd.Series(s.values, index=days).groupby(level=0).sum()
        m = s.mean(); 
        if len(x) < 3: return np.nan
        return m / (x.std(ddof=1) * np.sqrt(len(x)) / len(s)) if x.std() > 0 else np.nan
    def summ(sub, col="ex20"):
        sub = sub[sub[col].notna()]
        return pd.Series({"n": len(sub), "mean": sub[col].mean(), "t": tday(sub[col], sub["day"]),
                          "days": sub["day"].nunique()})
    # regime grid: excess 20d by trend x agitation on grid
    out["grid_by_regime"] = G.groupby(["trend", "agit"]).apply(summ).round(4)
    # z-bins of today's 1-day move, grid, by agitation
    G["zbin"] = pd.cut(G.z, [-99, -2, -1, 0, 1, 2, 99])
    out["z_today_by_agit"] = G.groupby(["agit", "zbin"]).apply(summ).round(4)
    # 20d return z bins
    G["r20bin"] = pd.qcut(G.ret20z, 5, duplicates="drop")
    out["ret20z_quint_by_agit"] = G.groupby(["agit", "r20bin"]).apply(summ).round(4)
    # situation: zlag2<=-2 & slide<0 vs zlag2<=-2 & slide>=0, calm, all bars (overlapping, informative) then first per grid cell
    S = D[(D.zlag2 <= -2) & D.fwd20.notna()].copy()
    S["slid"] = np.where(S.slide2 < 0, "slid", "bounced")
    S["cell"] = S.pos // 20
    S1 = S.sort_values("pos").groupby(["coin", "win", "cell", "slid"]).head(1)
    out["sharp_fall_slid_vs_bounced"] = S1.groupby(["agit", "slid"]).apply(summ).round(4)
    out["sharp_fall_calm_by_trend"] = S1[S1.agit == "calm"].groupby(["trend", "slid"]).apply(summ).round(4)
    # sharp up days (mirror) followed by drift
    U = D[(D.zlag2 >= 2) & D.fwd20.notna()].copy()
    U["slid"] = np.where(U.slide2 > 0, "kept_rising", "gave_back")
    U["cell"] = U.pos // 20
    U1 = U.sort_values("pos").groupby(["coin", "win", "cell", "slid"]).head(1)
    out["sharp_rise_mirror"] = U1.groupby(["agit", "slid"]).apply(summ).round(4)
    # weekday of daily returns
    D["r1"] = D.groupby(["coin", "win"]).fwd5.transform(lambda s: s)  # placeholder
    return out
