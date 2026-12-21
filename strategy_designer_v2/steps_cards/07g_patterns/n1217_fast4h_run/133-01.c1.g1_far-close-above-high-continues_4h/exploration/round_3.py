def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats as st
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            if len(b) < 60: continue
            h, l, c, v = b.high, b.low, b.close, b.volume
            H6 = h.shift(1).rolling(6).max()
            rng = (h - l).shift(1).rolling(30).mean()
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "day": pd.to_datetime(b.timestamp).dt.floor("D"),
                "agit": b.regime_agitation, "trend": b.regime_trend,
                "up_pierce": (h - H6) / rng, "up_close": (c - H6) / rng,
                "back": (h - c) / rng, "inside": (H6 - c) / rng,
                "vr": v / v.shift(1).rolling(30).mean(),
                "f3": c.shift(-3) / c - 1, "f6": c.shift(-6) / c - 1, "f9": c.shift(-9) / c - 1,
            })
            for k in (3, 6, 9): d[f"g{k}"] = (np.arange(len(b)) % k == 0)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for k in (3, 6, 9):
        dr = D[D[f"g{k}"]].groupby("coin")[f"f{k}"].mean()
        D[f"u{k}"] = D[f"f{k}"] - D.coin.map(dr)

    def stat(sub, col, sign, grid):
        s = sub[sub[grid]].dropna(subset=[col])
        if len(s) < 15: return pd.Series({"n": len(s), "mean%": np.nan, "t": np.nan, "days": 0})
        x = sign * s[col]; m = x.mean()
        se = np.sqrt(((x - m).groupby(s.day).sum() ** 2).sum()) / len(x)
        return pd.Series({"n": len(s), "mean%": 100 * m, "t": m / se if se > 0 else np.nan, "days": s.day.nunique()})

    sw = (D.up_pierce > 0) & (D.up_close < 0)
    calm = D.agit == "calm"
    out = {}
    res = {}
    for k in (3, 6, 9):
        g = f"g{k}"; u = f"u{k}"
        a = D[calm & sw & D[g]][u].dropna(); b_ = D[calm & ~sw & D[g]][u].dropna()
        wt = st.ttest_ind(-a, -b_, equal_var=False)
        res[f"{k} bars"] = pd.Series({"sweep short %": -100 * a.mean(), "other calm short %": -100 * b_.mean(),
                                      "diff %": 100 * (-a.mean() + b_.mean()), "welch t": wt.statistic,
                                      "n sweep": len(a), "n other": len(b_)})
    out["calm_sweep_vs_other_calm"] = pd.DataFrame(res).T
    out["calm_sweep_by_trend_u6"] = pd.DataFrame({t: stat(g, "u6", -1, "g6") for t, g in D[calm & sw].groupby("trend")}).T
    out["calm_sweep_by_trend_u9"] = pd.DataFrame({t: stat(g, "u9", -1, "g9") for t, g in D[calm & sw].groupby("trend")}).T
    C = D[calm & sw & D.g6].dropna(subset=["u6"])
    res = {}
    for col in ["up_pierce", "back", "inside", "vr"]:
        r = st.spearmanr(C[col], -C.u6)
        res[col] = pd.Series({"spearman": r.correlation, "p": r.pvalue, "n": len(C)})
    out["calm_sweep_grading_u6"] = pd.DataFrame(res).T
    W = D[calm & sw]
    byw = pd.DataFrame({w: stat(g, "u6", -1, "g6") for w, g in W.groupby("win")}).T
    out["calm_sweep_by_window_u6"] = byw
    out["share_windows_positive"] = float((byw["mean%"] > 0).mean())
    return out
