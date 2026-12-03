def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    drift2 = {}
    for coin, wins in data["bars"].items():
        rs = []
        for w, b in wins.items():
            c = b["close"].values
            idx = np.arange(0, len(c) - 2, 2)
            rs.extend(list(c[idx + 2] / c[idx] - 1))
        drift2[coin] = np.mean(rs)
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values; hi = b["high"].values; lo = b["low"].values
            rng = hi - lo
            cl = np.where(rng > 0, (c - lo) / np.where(rng > 0, rng, 1), np.nan)
            r1 = pd.Series(c).pct_change().values
            fc = b["forecast"].values
            raw = b["debug_info.components.close_loc.last_history_value"].values if "debug_info.components.close_loc.last_history_value" in b else np.full(len(c), np.nan)
            n = len(c)
            for t in range(0, n - 2, 2):
                if not (b.loc[t, "regime_trend"] == "rising" and b.loc[t, "regime_agitation"] == "calm"):
                    continue
                f2raw = c[t + 2] / c[t] - 1
                rows.append({"coin": coin, "w": w, "day": pd.Timestamp(b.loc[t, "timestamp"]).normalize(),
                             "year": pd.Timestamp(b.loc[t, "timestamp"]).year,
                             "cl": cl[t], "r1": r1[t], "fc": fc[t], "raw": raw[t],
                             "f2": f2raw - drift2[coin], "f2raw": f2raw})
    df = pd.DataFrame(rows)
    up = df[df["r1"] > 0].dropna(subset=["cl", "f2"]).copy()
    out["drift2_pct"] = pd.Series(drift2) * 100
    # compare gradient: raw close location vs engine forecast on same cases
    s = {}
    for nm, col in [("cl", "cl"), ("absfc", "fc"), ("raw_hist", "raw")]:
        x = up[[col, "f2"]].dropna()
        xv = x[col].abs() if nm == "absfc" else x[col]
        r = stats.linregress(xv, x["f2"])
        s[nm] = {"slope": r.slope, "t": r.slope / r.stderr, "n": len(x),
                 "corr_with_cl": np.corrcoef(xv, up.loc[x.index, "cl"])[0, 1]}
    out["slope_compare_up_h2"] = pd.DataFrame(s).T
    # day-clustered t for cl slope
    up["resid_x"] = up["cl"] - up["cl"].mean()
    up["prod"] = up["resid_x"] * (up["f2"] - up["f2"].mean())
    g = up.groupby("day")["prod"].sum()
    slope = up["prod"].sum() / (up["resid_x"] ** 2).sum()
    se = np.sqrt((g ** 2).sum()) / (up["resid_x"] ** 2).sum()
    out["cl_slope_day_clustered"] = pd.Series({"slope": slope, "t": slope / se, "days": g.size})
    # terciles of cl on up days: mean drift-adjusted and raw (short side total move = -raw)
    up["clt"] = pd.qcut(up["cl"], 3, labels=["lo", "mid", "hi"])
    def summ(x):
        return pd.Series({"n": len(x), "adj%": 100 * x["f2"].mean(),
                          "t_adj": x["f2"].mean() / (x["f2"].std() / np.sqrt(len(x))),
                          "raw%": 100 * x["f2raw"].mean(), "days": x["day"].nunique()})
    out["up_terciles_h2"] = up.groupby("clt").apply(summ)
    # by window, hi tercile and slope sign
    bw = up.groupby("w").apply(lambda x: pd.Series({"n": len(x), "hi_adj%": 100 * x.loc[x["clt"] == "hi", "f2"].mean(),
                                                   "corr": x[["cl", "f2"]].corr().iloc[0, 1] if len(x) > 4 else np.nan}))
    out["by_window"] = bw
    out["share_windows_corr_neg"] = float((bw["corr"] < 0).mean())
    # leave one coin out slope
    lo = {}
    for cn in up["coin"].unique():
        x = up[up["coin"] != cn]
        r = stats.linregress(x["cl"], x["f2"])
        lo[cn] = {"slope": r.slope, "t": r.slope / r.stderr, "n": len(x)}
    out["leave_coin_out"] = pd.DataFrame(lo).T
    # all days (up and down): cl slope, plus within down days
    dn = df[df["r1"] <= 0].dropna(subset=["cl", "f2"])
    r = stats.linregress(dn["cl"], dn["f2"])
    out["down_days_cl_slope"] = pd.Series({"slope": r.slope, "t": r.slope / r.stderr, "n": len(dn)})
    # up days with cl above median only: gradient at the high end
    hiu = up[up["cl"] > up["cl"].median()]
    r = stats.linregress(hiu["cl"], hiu["f2"])
    out["upper_half_cl_slope"] = pd.Series({"slope": r.slope, "t": r.slope / r.stderr, "n": len(hiu)})
    return out
