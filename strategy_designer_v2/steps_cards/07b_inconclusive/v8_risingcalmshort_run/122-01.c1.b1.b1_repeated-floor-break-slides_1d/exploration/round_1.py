def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    for coin, ws in bars.items():
        # coin's normal drift per horizon, non-overlapping grid
        for h in (5, 10, 20):
            rets = []
            for w, b in ws.items():
                c = b["close"].values
                for i in range(0, len(c) - h, h):
                    rets.append(c[i + h] / c[i] - 1)
            drift[(coin, h)] = np.mean(rets) if rets else np.nan
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; lo = b["low"].values
            n = len(b)
            prior_low = pd.Series(lo).shift(1).rolling(20).min().values
            rc = ((b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")).values
            brk = (c < prior_low)
            last_brk = -10**9
            for i in range(n):
                if np.isnan(prior_low[i]):
                    continue
                if brk[i]:
                    age = i - last_brk
                if rc[i]:
                    depth = c[i] / prior_low[i] - 1 if not np.isnan(prior_low[i]) else np.nan
                    rec = {"coin": coin, "win": w, "i": i, "break": bool(brk[i]),
                           "age": (i - last_brk) if brk[i] else np.nan,
                           "depth": depth, "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                           "day": pd.Timestamp(b["timestamp"].iloc[i]).normalize(),
                           "ret1": c[i - 1] / c[i - 20] - 1 if i >= 20 else np.nan}
                    for h in (5, 10, 20):
                        if i + h < n:
                            r = c[i + h] / c[i] - 1
                            rec[f"u{h}"] = -(r - drift[(coin, h)])
                            rec[f"t{h}"] = -r
                            rec[f"cell{h}"] = i // h
                        else:
                            rec[f"u{h}"] = np.nan
                    rows.append(rec)
                if brk[i]:
                    last_brk = i
    df = pd.DataFrame(rows)
    out = {}

    def daytest(s, h):
        s = s.dropna(subset=[f"u{h}"])
        s = s.drop_duplicates(subset=["coin", "win", f"cell{h}"])
        if len(s) < 3:
            return pd.Series({"n": len(s), "mean": np.nan, "t_day": np.nan, "days": 0})
        m = s[f"u{h}"].mean()
        dev = (s[f"u{h}"] - m).groupby(s["day"]).sum()
        D = len(dev)
        se = np.sqrt((dev ** 2).sum() * D / max(D - 1, 1)) / len(s)
        return pd.Series({"n": len(s), "mean": m, "t_day": m / se if se > 0 else np.nan, "days": D,
                          "share_pos": (s[f"u{h}"] > 0).mean(), "median": s[f"u{h}"].median()})

    br = df[df["break"]]
    nb = df[~df["break"]]
    out["by_horizon_breaks"] = pd.DataFrame({h: daytest(br, h) for h in (5, 10, 20)}).T
    out["by_horizon_nonbreak_rc_days"] = pd.DataFrame({h: daytest(nb, h) for h in (5, 10, 20)}).T
    out["breaks_by_coin_h20"] = br.groupby("coin").apply(lambda s: daytest(s, 20))
    out["breaks_by_year_h20"] = br.groupby("year").apply(lambda s: daytest(s, 20))
    out["breaks_by_window_h20"] = br.groupby("win").apply(lambda s: daytest(s, 20))
    br = br.copy()
    br["age_bin"] = pd.cut(br["age"], [0, 3, 10, 30, 60, 10**10])
    out["breaks_by_age_h20"] = br.groupby("age_bin").apply(lambda s: daytest(s, 20))
    out["breaks_by_age_h10"] = br.groupby("age_bin").apply(lambda s: daytest(s, 10))
    br["depth_q"] = pd.qcut(br["depth"], 3, labels=["shallow", "mid", "deep"], duplicates="drop")
    out["breaks_by_depth_h20"] = br.groupby("depth_q").apply(lambda s: daytest(s, 20))
    out["breaks_by_depth_h10"] = br.groupby("depth_q").apply(lambda s: daytest(s, 10))
    br["ret1_q"] = pd.qcut(br["ret1"], 3, labels=["low", "mid", "high"], duplicates="drop")
    out["breaks_by_prior20ret_h20"] = br.groupby("ret1_q").apply(lambda s: daytest(s, 20))
    # forecast/allocation check
    fc = []
    for coin, ws in bars.items():
        for w, b in ws.items():
            fc.append(pd.Series({"coin": coin, "win": w, "n_short": (b["postRebalance_current_allocation"] < 0).sum(),
                                 "n_fc": (b["forecast"] < 0).sum()}))
    out["positions_by_coin"] = pd.DataFrame(fc).groupby("coin")[["n_short", "n_fc"]].sum()
    out["counts"] = pd.Series({"rc_days": len(df), "breaks": int(df["break"].sum())})
    return out
