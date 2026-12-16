def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    Hs = (1, 2, 3, 5, 7, 10)
    drift, usual = {}, {}
    for coin, wins in bars.items():
        for H in Hs:
            rets = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - H, H)
                rets += list(c[idx + H] / c[idx] - 1)
            drift[(coin, H)] = np.mean(rets) if rets else np.nan
            usual[(coin, H)] = np.std(rets, ddof=1) if len(rets) > 1 else np.nan
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            vr = v / v.shift(1).rolling(30).mean()
            up = c.pct_change()
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            ts = pd.to_datetime(b["timestamp"])
            f = b["forecast"].fillna(0)
            past5 = c / c.shift(5) - 1
            for H in Hs:
                fwd = c.shift(-H) / c - 1
                cell = np.arange(len(b)) // H
                d = pd.DataFrame({"coin": coin, "win": w, "H": H, "vr": vr, "up": up,
                                  "past5": past5, "rc": rc, "fwd": fwd, "cell": cell,
                                  "fc": f, "day": ts.dt.floor("D"), "year": ts.dt.year,
                                  "usual": usual[(coin, H)]})
                d["xs"] = -(d["fwd"] - drift[(coin, H)])
                d["tot"] = -d["fwd"]
                d = d[d["rc"] & (d["up"] > 0)].dropna(subset=["vr", "fwd"])
                # first qualifying bar per grid cell
                rows.append(d.sort_index().groupby("cell", as_index=False).head(100))
    df = pd.concat(rows)
    def summ(g):
        dd = g.groupby("day")["xs"].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        return pd.Series({"n": len(g), "days": len(dd), "mean_xs": g["xs"].mean(),
                          "mean_tot": g["tot"].mean(), "strength": (g["xs"] / g["usual"]).mean(),
                          "t_day": t})
    def first(s):
        return s.groupby(["coin", "win", "H", "cell"], as_index=False).head(1)
    out = {}
    thin = first(df[df["vr"] < 1])
    thick = first(df[df["vr"] >= 1])
    out["thin_firstcell_by_H"] = thin.groupby("H").apply(summ)
    out["thick_firstcell_by_H"] = thick.groupby("H").apply(summ)
    bet = first(df[(df["vr"] < 1) & (df["fc"] <= -2)])
    out["forecast_bets_by_H"] = bet.groupby("H").apply(summ)
    allup = first(df)
    for H in (3, 5):
        s = allup[allup["H"] == H].copy()
        s["vrq"] = pd.qcut(s["vr"], 5)
        out[f"allup_by_vr_quintile_H{H}"] = s.groupby("vrq").apply(summ)
        r = stats.spearmanr(s["vr"], s["xs"])
        out[f"spearman_allup_H{H}"] = f"rho {r[0]:.3f} p {r[1]:.3f} n {len(s)}"
    t5 = thin[thin["H"] == 5].copy()
    out["thin5_by_coin"] = t5.groupby("coin").apply(summ)
    out["thin5_by_year"] = t5.groupby("year").apply(summ)
    t5["upq"] = pd.qcut(t5["up"], 3, labels=["small", "mid", "large"])
    out["thin5_by_upsize"] = t5.groupby("upq").apply(summ)
    t5["p5q"] = pd.qcut(t5["past5"], 3, labels=["low", "mid", "high"])
    out["thin5_by_past5"] = t5.groupby("p5q").apply(summ)
    r = stats.spearmanr(t5["vr"], t5["xs"])
    out["spearman_thin_H5"] = f"rho {r[0]:.3f} p {r[1]:.3f} n {len(t5)}"
    t3 = thin[thin["H"] == 3]
    r = stats.spearmanr(t3["vr"], t3["xs"])
    out["spearman_thin_H3"] = f"rho {r[0]:.3f} p {r[1]:.3f} n {len(t3)}"
    a5 = allup[allup["H"] == 5]
    out["thin_minus_thick_H5_welch"] = str(stats.ttest_ind(a5[a5.vr < 1]["xs"], a5[a5.vr >= 1]["xs"], equal_var=False))
    return out
