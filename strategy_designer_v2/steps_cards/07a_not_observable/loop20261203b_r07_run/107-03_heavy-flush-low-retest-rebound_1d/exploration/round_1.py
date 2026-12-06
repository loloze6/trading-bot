def explore(data):
    import pandas as pd, numpy as np
    rows = []
    cases = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            n = len(b)
            lowmin = b["low"].rolling(30).min().shift(1)
            # volume of the low day
            lowvol = pd.Series(np.nan, index=b.index)
            for t in range(30, n):
                seg = b["low"].iloc[t-30:t]
                j = seg.idxmin()
                lowvol.iloc[t] = b["volume"].iloc[j]
            dist = (b["close"] / lowmin - 1) * 100
            sit = (dist.between(-2, 2)) & (b["volume"] < lowvol)
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            fc = b["forecast"].fillna(0)
            rows.append({"coin": coin, "window": w, "bars": n,
                         "regime_bars": int(reg.sum()),
                         "near_low_any": int(dist.between(-2, 2).sum()),
                         "situation_any_regime": int(sit.sum()),
                         "situation_in_regime": int((sit & reg).sum()),
                         "fc_pos_bars": int((fc > 0).sum())})
            r5 = b["close"].shift(-5) / b["close"] - 1
            for t in range(0, n, 5):
                cell = range(t, min(t+5, n))
                hits = [i for i in cell if sit.iloc[i]]
                if hits:
                    i = hits[0]
                    cases.append({"coin": coin, "window": w, "in_regime": bool(reg.iloc[i]),
                                  "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                                  "r5": r5.iloc[i]})
    df = pd.DataFrame(rows)
    c = pd.DataFrame(cases)
    per_coin = df.groupby("coin")[["bars", "regime_bars", "near_low_any", "situation_any_regime", "situation_in_regime", "fc_pos_bars"]].sum()
    per_win = df.groupby("window")[["bars", "regime_bars", "situation_any_regime", "situation_in_regime"]].sum()
    byreg = c.groupby(["trend", "agit"])["r5"].agg(["count", "mean", "std"])
    inreg = c[c.in_regime]["r5"].dropna()
    return {"per_coin": per_coin, "per_window": per_win,
            "grid_cases_by_regime": byreg,
            "regime_share_of_bars": df["regime_bars"].sum() / df["bars"].sum(),
            "grid_cases_in_regime_n": len(inreg),
            "grid_cases_in_regime_mean_std": f"{inreg.mean():.4f} / {inreg.std():.4f}",
            "grid_cases_all_n": len(c)}
