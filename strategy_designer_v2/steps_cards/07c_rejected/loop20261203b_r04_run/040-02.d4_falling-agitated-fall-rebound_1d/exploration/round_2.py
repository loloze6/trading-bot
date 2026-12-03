def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            r1 = c / c.shift(1) - 1
            sd = r1.rolling(30, min_periods=20).std()
            z = r1 / sd
            zs = (z - z.rolling(60, min_periods=20).mean()) / z.rolling(60, min_periods=20).std()
            pp = b["debug_info.components"].apply(lambda d: (d.get("scaled_fall", {}) or {}).get("post_pipeline_value") if isinstance(d, dict) else np.nan) if "debug_info.components" in b else np.nan
            ts = pd.to_datetime(b["timestamp"])
            fwd1 = c.shift(-1) / c - 1
            fwd2 = c.shift(-2) / c - 1
            d = pd.DataFrame({"coin": coin, "w": w, "fwd1": fwd1, "fwd2": fwd2, "r1": r1, "z": z, "zs": zs,
                              "pp": pd.to_numeric(pp, errors="coerce"), "fc": b["forecast"].astype(float),
                              "alloc": b["postRebalance_current_allocation"].astype(float),
                              "trend": b["regime_trend"], "agit": b["regime_agitation"],
                              "year": ts.dt.year, "day": ts.dt.floor("D"), "pos": np.arange(len(b))})
            rows.append(d)
    A = pd.concat(rows)
    A = A.join(A.groupby("coin")["fwd1"].mean().rename("dr1"), on="coin")
    A["ex1"] = A["fwd1"] - A["dr1"]
    A["gain"] = A["alloc"] * A["fwd1"]
    out = {}
    def tday(s, days):
        g = s.groupby(days).sum(); n = len(g)
        return s.mean(), g.mean() / (g.std(ddof=1) / np.sqrt(n)), n
    def slope_day(x, y, days):
        X = x - x.mean(); b = (X * y).sum() / (X ** 2).sum()
        e = y - y.mean() - b * X
        sc = (X * e).groupby(days).sum(); G = len(sc)
        se = np.sqrt((sc ** 2).sum() * G / (G - 1)) / (X ** 2).sum()
        return b, b / se, G
    res = []
    for name, m in [("FA", (A.trend == "falling") & (A.agit == "agitated")),
                    ("falling calm", (A.trend == "falling") & (A.agit == "calm")),
                    ("agitated nonfalling", (A.trend != "falling") & (A.agit == "agitated") & (A.trend != "unknown")),
                    ("calm nonfalling", (A.trend != "falling") & (A.agit == "calm") & (A.trend != "unknown"))]:
        S = A[m].dropna(subset=["ex1", "z"])
        b, t, G = slope_day(-S["z"], S["ex1"], S["day"])
        Sd = S[S.z < 0]
        b2, t2, G2 = slope_day(-Sd["z"], Sd["ex1"], Sd["day"])
        mu, tm, n = tday(Sd["ex1"], Sd["day"])
        S2 = S[S.pos % 2 == 0].dropna(subset=["fwd2"])
        b3, t3, G3 = slope_day(-S2["z"], S2["fwd2"], S2["day"])
        res.append(dict(reg=name, n=len(S), slope_allz=b, t_allz=t, days=G, slope_down=b2, t_down=t2,
                        mean_ex_down=mu, t_mean_down=tm, slope2d_allz=b3, t2d=t3, n2=len(S2)))
    out["regimes_slopes_h1"] = pd.DataFrame(res)
    F = A[(A.trend == "falling") & (A.agit == "agitated")].dropna(subset=["ex1"])
    out["FA_corr_z_zs_pp"] = F[["z", "zs", "pp", "fc", "alloc"]].corr()
    P = F.dropna(subset=["pp"])
    b, t, G = slope_day(P["pp"], P["ex1"], P["day"])
    out["FA_slope_on_pp"] = pd.Series({"n": len(P), "slope": b, "t": t, "days": G,
                                       "n_pos": int((P.pp > 0).sum())})
    F2 = F.copy()
    F2["state"] = np.where(F2.z < 0, np.where(F2.pp > 0, "down_fc>0", "down_fc0"), np.where(F2.pp > 0, "up_fc>0", "up"))
    out["FA_by_state"] = F2.groupby("state")["ex1"].agg(["count", "mean"])
    out["FA_by_window_down"] = F[F.z < 0].groupby("w").apply(lambda g: pd.Series({"n": len(g), "mean_ex": g.ex1.mean(),
        "corr": np.corrcoef(-g.z, g.ex1)[0, 1] if len(g) > 3 else np.nan, "book_gain_mean": g.gain.mean()}))
    out["FA_book_gain"] = pd.Series({"held_share": float((F.alloc > 0).mean()),
                                     "mean_gain": F.gain.mean(), "mean_gain_when_held": F[F.alloc > 0].gain.mean(),
                                     "mean_alloc_when_held": F[F.alloc > 0].alloc.mean()})
    return out
