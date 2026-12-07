def explore(data):
    import pandas as pd, numpy as np
    rows = []
    sit = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            n = len(b)
            prior_max = c.shift(1).rolling(60).max()
            brk = (c > prior_max)
            prior_brk = brk.shift(1).rolling(20).sum()
            sbreak = brk & (prior_brk == 0)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            fwd = c.shift(-20) / c - 1
            f = b["forecast"].astype(float)
            fcase = (f.diff() >= 2) & (f > 0)
            rows.append({"coin": coin, "window": w, "bars": n,
                         "rc_share": rc.mean(),
                         "rising_share": (b["regime_trend"] == "rising").mean(),
                         "calm_share": (b["regime_agitation"] == "calm").mean(),
                         "unknown_share": ((b["regime_trend"] == "unknown") | (b["regime_agitation"] == "unknown")).mean(),
                         "break_all": int(sbreak.sum()),
                         "break_rc": int((sbreak & rc).sum()),
                         "break_rc_fwd_inside": int((sbreak & rc & fwd.notna()).sum()),
                         "fc_rises": int(fcase.sum()),
                         "fc_pos_bars": int((f > 0).sum())})
            for i in np.where(sbreak & fwd.notna())[0]:
                sit.append({"coin": coin, "window": w, "rc": bool(rc[i]),
                            "trend": b["regime_trend"][i], "agit": b["regime_agitation"][i],
                            "fwd": fwd[i]})
    df = pd.DataFrame(rows)
    s = pd.DataFrame(sit)
    by_coin = df.groupby("coin")[["bars", "break_all", "break_rc", "break_rc_fwd_inside", "fc_rises"]].sum()
    by_coin["rc_share"] = df.groupby("coin").apply(lambda g: (g.rc_share * g.bars).sum() / g.bars.sum())
    by_win = df.groupby("window")[["bars", "break_all", "break_rc", "break_rc_fwd_inside", "fc_rises"]].sum()
    by_win["rc_share"] = df.groupby("window").apply(lambda g: (g.rc_share * g.bars).sum() / g.bars.sum())
    by_win["unknown_share"] = df.groupby("window").apply(lambda g: (g.unknown_share * g.bars).sum() / g.bars.sum())
    by_win = by_win.loc[sorted(by_win.index, key=lambda x: int(x[1:]))]
    reg = s.groupby(["trend", "agit"])["fwd"].agg(["count", "mean", "std"])
    bars_per_win = df.groupby("window")["bars"].mean()
    return {"by_coin": by_coin, "by_window": by_win, "breaks_by_regime_fwd": reg,
            "bars_per_window_mean": float(df["bars"].mean()),
            "rc_break_fwd_std": float(s.loc[s.rc, "fwd"].std()) if s.rc.any() else np.nan}
