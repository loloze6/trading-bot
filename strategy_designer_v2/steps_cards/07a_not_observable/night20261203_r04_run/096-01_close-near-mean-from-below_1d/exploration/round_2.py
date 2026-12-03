def explore(data):
    import pandas as pd, numpy as np
    rows = []
    fcs = []
    comps = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            inr = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            sub = b[inr]
            fcs.append(sub["forecast"])
            cols = [c for c in b.columns if c.startswith("debug_info.components.")]
            comps.append(sub[cols])
            grid = b.iloc[::5]
            ginr = (grid["regime_trend"] == "falling") & (grid["regime_agitation"] == "calm")
            gcase = ginr & (grid["forecast"] < 0)
            # cases need t+5 inside window
            pos = np.arange(0, len(b), 5)
            valid = pos + 5 < len(b)
            gcase_valid = int((gcase.values & valid).sum())
            yr = pd.to_datetime(b["timestamp"]).dt.year
            rows.append({"coin": coin, "window": w, "year": int(yr.mode().iloc[0]), "bars": len(b),
                         "in_regime": int(inr.sum()), "fc_neg_in_regime": int((sub["forecast"] < 0).sum()),
                         "grid_cases": gcase_valid})
    df = pd.DataFrame(rows)
    fc = pd.concat(fcs)
    cp = pd.concat(comps)
    desc = cp.describe().T[["count", "mean", "std", "min", "max"]]
    # recompute percent distance below SMA200 and its 200-bar z inside each window
    zs = []; dists = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            c = b["close"]
            d = c / c.rolling(200, min_periods=200).mean() - 1
            z = (d - d.rolling(200, min_periods=50).mean()) / d.rolling(200, min_periods=50).std()
            inr = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "calm")
            dists.append(d[inr].dropna()); zs.append(z[inr].dropna())
    dd = pd.concat(dists); zz = pd.concat(zs)
    return {"per window": df,
            "per coin": df.groupby("coin")[["bars", "in_regime", "fc_neg_in_regime", "grid_cases"]].sum(),
            "per year": df.groupby("year")[["in_regime", "grid_cases"]].sum(),
            "forecast value counts in regime": fc.round(3).value_counts().head(10),
            "forecast nunique in regime": int(fc.round(4).nunique()),
            "component columns in regime": desc,
            "pct dist from SMA200 in regime (within-window)": dd.describe(),
            "share dist below 0": float((dd < 0).mean()) if len(dd) else np.nan,
            "z of dist in regime": zz.describe(),
            "share z>0 (closer than usual)": float((zz > 0).mean()) if len(zz) else np.nan}
