def explore(data):
    import pandas as pd, numpy as np
    out = {}
    bars = data["bars"]
    # regime slots and forecast use
    rows = []
    for c, ws in bars.items():
        for w, df in ws.items():
            rows.append({"coin": c, "window": w, "n": len(df),
                         "y2_nonnull": df["us_2y_yield"].notna().sum(),
                         "fc_nonzero": (df["forecast"].fillna(0) != 0).sum(),
                         "pos_nonzero": (df["postRebalance_current_allocation"].fillna(0).abs() > 1e-9).sum()})
    r = pd.DataFrame(rows)
    out["per_coin"] = r.groupby("coin")[["n", "y2_nonnull", "fc_nonzero", "pos_nonzero"]].sum()
    reg = pd.concat([df["regime"] for ws in bars.values() for df in ws.values()])
    out["regime_slots"] = reg.value_counts()
    # pooled yield series by date
    ys = []
    for c, ws in bars.items():
        for w, df in ws.items():
            s = df[["timestamp", "us_2y_yield"]].copy()
            s["window"] = w
            ys.append(s)
    y = pd.concat(ys).dropna(subset=["us_2y_yield"])
    y["timestamp"] = pd.to_datetime(y["timestamp"])
    y = y.groupby("timestamp").agg(y2=("us_2y_yield", "first"), window=("window", "first")).sort_index()
    y = y.asfreq("D")
    y["y2"] = y["y2"].ffill()
    y["window"] = y["window"].ffill()
    out["y2_level_desc"] = y["y2"].describe()
    ch = y["y2"].diff(20)
    mabs = ch.abs().shift(1).rolling(365, min_periods=91).mean()
    z_mabs = ch / mabs * 10
    sd = ch.rolling(365, min_periods=91).std()
    mu = ch.rolling(365, min_periods=91).mean()
    z_std = (ch - mu) / sd * 10
    out["z_mabs_desc"] = z_mabs.describe()
    out["z_std_desc"] = z_std.describe()
    yr = y.index.year
    tab = pd.DataFrame({"days": z_mabs.notna().groupby(yr).sum(),
                        "mabs_ge20": (z_mabs >= 20).groupby(yr).sum(),
                        "std_ge20": (z_std >= 20).groupby(yr).sum(),
                        "std_ge10": (z_std >= 10).groupby(yr).sum(),
                        "mabs_ge10": (z_mabs >= 10).groupby(yr).sum()})
    out["by_year"] = tab
    # Is the yield in percent or fraction? raw change stats
    out["ch20_desc"] = ch.describe()
    # how many 20-day grid cells per window have a mabs>=20 day, joint with coin 20d ret>=0
    cnt = []
    for c, ws in bars.items():
        for w, df in ws.items():
            d = df.copy()
            d["timestamp"] = pd.to_datetime(d["timestamp"])
            d = d.set_index("timestamp")
            ret = d["close"] / d["close"].shift(20) - 1
            zm = z_mabs.reindex(d.index)
            zs = z_std.reindex(d.index)
            cell = np.arange(len(d)) // 20
            s1 = (zm >= 20) & (ret >= 0)
            s2 = (zs >= 20) & (ret >= 0)
            cnt.append({"coin": c, "window": w,
                        "cells_mabs": pd.Series(s1.values).groupby(cell).any().sum(),
                        "cells_std": pd.Series(s2.values).groupby(cell).any().sum(),
                        "bars_yield_only_mabs": int((zm >= 20).sum())})
    cdf = pd.DataFrame(cnt)
    out["cells_by_coin"] = cdf.groupby("coin")[["cells_mabs", "cells_std", "bars_yield_only_mabs"]].sum()
    out["cells_by_window"] = cdf.groupby("window")[["cells_mabs", "cells_std"]].sum()
    return out
