def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    usual = {}
    for coin, wins in bars.items():
        for H in (1, 3, 5, 10):
            rets = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - H, H)
                rets += list(c[idx + H] / c[idx] - 1)
            drift[(coin, H)] = np.mean(rets) if rets else np.nan
            usual[(coin, H)] = np.std(rets, ddof=1) if len(rets) > 1 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]
            vr = v / v.shift(1).rolling(30).mean()
            up = c.pct_change()
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            ts = pd.to_datetime(b["timestamp"])
            for H in (1, 3, 5, 10):
                fwd = c.shift(-H) / c - 1
                grid = (np.arange(len(b)) % H == 0)
                d = pd.DataFrame({"coin": coin, "win": w, "H": H, "vr": vr, "up": up,
                                  "rc": rc, "fwd": fwd, "grid": grid,
                                  "day": ts.dt.floor("D"), "year": ts.dt.year,
                                  "usual": usual[(coin, H)]})
                d["xs"] = -(d["fwd"] - drift[(coin, H)])
                d["tot"] = -d["fwd"]
                rows.append(d)
    df = pd.concat(rows).dropna(subset=["vr", "up", "fwd"])
    df = df[df["rc"] & (df["up"] > 0) & df["grid"]]
    def summ(g):
        dd = g.groupby("day")["xs"].sum()
        t = dd.mean() / (dd.std(ddof=1) / np.sqrt(len(dd))) if len(dd) > 2 else np.nan
        return pd.Series({"n": len(g), "days": len(dd), "mean_xs": g["xs"].mean(),
                          "mean_tot": g["tot"].mean(), "strength": (g["xs"] / g["usual"]).mean(),
                          "t_day": t})
    out = {}
    thin = df[df["vr"] < 1]
    thick = df[df["vr"] >= 1]
    out["thin_by_H"] = thin.groupby("H").apply(summ)
    out["thick_by_H"] = thick.groupby("H").apply(summ)
    for H in (5, 10):
        s = df[df["H"] == H].copy()
        s["vrq"] = pd.cut(s["vr"], [0, 0.5, 0.7, 0.85, 1.0, 1.3, 2, 100])
        out[f"by_vr_H{H}"] = s.groupby("vrq").apply(summ)
    t5 = thin[thin["H"] == 5].copy()
    out["thin5_by_coin"] = t5.groupby("coin").apply(summ)
    out["thin5_by_window"] = t5.groupby("win").apply(summ)
    out["thin5_by_year"] = t5.groupby("year").apply(summ)
    t5["upq"] = pd.qcut(t5["up"], 3, labels=["small", "mid", "large"])
    out["thin5_by_upsize"] = t5.groupby("upq").apply(summ)
    allrc = df[df["H"] == 5]
    r = stats.spearmanr(allrc["vr"], allrc["xs"])
    out["spearman_vr_xs_H5_allup"] = f"rho {r[0]:.3f} p {r[1]:.3f} n {len(allrc)}"
    r = stats.spearmanr(t5["vr"], t5["xs"])
    out["spearman_vr_xs_H5_thin"] = f"rho {r[0]:.3f} p {r[1]:.3f} n {len(t5)}"
    return out
