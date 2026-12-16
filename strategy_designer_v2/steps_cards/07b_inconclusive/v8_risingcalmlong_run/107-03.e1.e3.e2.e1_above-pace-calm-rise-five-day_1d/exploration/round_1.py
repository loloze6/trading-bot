def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    H = [1, 3, 5, 10, 20]
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            up = (r1 > 0).astype(float)
            up20 = up.rolling(20).mean()
            ret20 = c / c.shift(20) - 1
            fc = b["forecast"].astype(float)
            rc = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            yr = pd.to_datetime(b["timestamp"]).dt.year
            for h in H:
                fwd = c.shift(-h) / c - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({"coin": coin, "win": w, "h": h, "pos": idx,
                                  "fwd": fwd.iloc[idx].values, "fc": fc.iloc[idx].values,
                                  "rc": rc.iloc[idx].values, "up20": up20.iloc[idx].values,
                                  "ret20": ret20.iloc[idx].values, "yr": yr.iloc[idx].values,
                                  "day": pd.to_datetime(b["timestamp"]).dt.floor("D").iloc[idx].values})
                rows.append(d)
    df = pd.concat(rows)
    df = df.dropna(subset=["fwd"])
    df["drift"] = df.groupby(["coin", "h"])["fwd"].transform("mean")
    df["ex"] = df["fwd"] - df["drift"]
    out = {}

    def slope(d, x):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 20 or d[x].std() == 0:
            return pd.Series({"n": len(d), "slope": np.nan, "t": np.nan})
        xm = d[x] - d[x].mean()
        b_ = (xm * d["ex"]).sum() / (xm ** 2).sum()
        res = d["ex"] - d["ex"].mean() - b_ * xm
        g = (xm * res).groupby(d["day"]).sum()
        se = np.sqrt((g ** 2).sum()) / (xm ** 2).sum()
        return pd.Series({"n": len(d), "slope": b_, "t": b_ / se})

    r = df[df.rc]
    out["by_horizon_fc"] = pd.DataFrame({h: slope(r[r.h == h], "fc") for h in H}).T
    out["by_horizon_up20"] = pd.DataFrame({h: slope(r[r.h == h], "up20") for h in H}).T
    out["by_horizon_ret20"] = pd.DataFrame({h: slope(r[r.h == h], "ret20") for h in H}).T
    r5 = r[r.h == 5].copy()
    out["by_coin_fc5"] = r5.groupby("coin").apply(lambda d: slope(d, "fc"))
    out["by_year_fc5"] = r5.groupby("yr").apply(lambda d: slope(d, "fc"))
    r5["fq"] = pd.cut(r5["fc"], [-0.1, 0.001, 5, 10, 15, 20.1])
    out["fc_bins_ex5"] = r5.groupby("fq")["ex"].agg(["count", "mean", "std"])
    r5["uq"] = pd.qcut(r5["up20"], 4, duplicates="drop")
    out["up20_bins_ex5"] = r5.groupby("uq")["ex"].agg(["count", "mean", "std"])
    # steadiness controlling ret20: residual of up20 on ret20
    d = r5.dropna(subset=["up20", "ret20"]).copy()
    bb = np.polyfit(d["ret20"], d["up20"], 1)
    d["up_res"] = d["up20"] - np.polyval(bb, d["ret20"])
    out["upres_h5"] = slope(d, "up_res")
    for h in [10, 20]:
        dd = r[r.h == h].dropna(subset=["up20", "ret20"]).copy()
        bb = np.polyfit(dd["ret20"], dd["up20"], 1)
        dd["up_res"] = dd["up20"] - np.polyval(bb, dd["ret20"])
        out[f"upres_h{h}"] = slope(dd, "up_res")
    out["share_rc_grid5"] = float(df[df.h == 5].rc.mean())
    return out
