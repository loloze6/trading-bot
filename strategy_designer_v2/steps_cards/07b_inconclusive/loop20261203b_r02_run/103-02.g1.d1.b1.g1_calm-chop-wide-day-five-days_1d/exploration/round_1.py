def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    out = {}
    def build(h):
        rows = []
        for coin, ws in bars.items():
            grids = []
            for w, df in ws.items():
                df = df.reset_index(drop=True)
                c = df["close"].values
                rng = (df["high"] - df["low"]).abs()
                ratio = rng / rng.rolling(20, min_periods=20).mean() - 1
                idx = np.arange(0, len(df) - h, h)
                fwd = c[idx + h] / c[idx] - 1
                g = pd.DataFrame({"coin": coin, "w": w, "fwd": fwd,
                                  "fc": df["forecast"].values[idx],
                                  "ratio": ratio.values[idx],
                                  "up": (df["close"] > df["open"]).values[idx],
                                  "year": pd.to_datetime(df["timestamp"]).dt.year.values[idx],
                                  "inreg": ((df["regime_trend"] == "choppy") & (df["regime_agitation"] == "calm")).values[idx]})
                grids.append(g)
            g = pd.concat(grids)
            g["ex"] = g["fwd"] - g["fwd"].mean()
            rows.append(g)
        return pd.concat(rows)
    def slope_t(d, x):
        d = d.dropna(subset=[x, "ex"])
        if len(d) < 10 or d[x].std() == 0: return (np.nan, np.nan, len(d))
        r = stats.linregress(d[x], d["ex"])
        return (r.slope, r.slope / r.stderr, len(d))
    hz = []
    for h in [1, 2, 3, 5, 7, 10, 15]:
        g = build(h); r = g[g.inreg]
        s, t, n = slope_t(r, "fc")
        s2, t2, n2 = slope_t(r, "ratio")
        pos = r[r.fc > 0]; z = r[r.fc == 0]
        q = pos.fc.quantile(2/3) if len(pos) else np.nan
        top = pos[pos.fc >= q]
        sa, ta, na = slope_t(g[~g.inreg], "ratio")
        hz.append({"h": h, "n": n, "slope_fc": s, "t_fc": t, "t_ratio": t2,
                   "mean_ex_zero": z.ex.mean(), "mean_ex_pos": pos.ex.mean(), "mean_ex_top": top.ex.mean(),
                   "n_top": len(top), "t_top_minus_zero": stats.ttest_ind(top.ex, z.ex, equal_var=False).statistic,
                   "t_ratio_outside_regime": ta})
    out["by_horizon"] = pd.DataFrame(hz)
    g = build(5); r = g[g.inreg].copy()
    pc = []
    for coin, d in r.groupby("coin"):
        s, t, n = slope_t(d, "fc")
        pc.append({"coin": coin, "n": n, "t": t, "zero": d[d.fc == 0].ex.mean(), "pos": d[d.fc > 0].ex.mean(), "npos": (d.fc > 0).sum()})
    out["by_coin_h5"] = pd.DataFrame(pc)
    py = []
    for y, d in r.groupby("year"):
        s, t, n = slope_t(d, "fc")
        py.append({"year": y, "n": n, "t": t, "zero": d[d.fc == 0].ex.mean(), "pos": d[d.fc > 0].ex.mean()})
    out["by_year_h5"] = pd.DataFrame(py)
    pos = r[r.fc > 0]
    out["pos_by_daydir_h5"] = pos.groupby("up").agg(n=("ex", "size"), mean_ex=("ex", "mean"), mean_fc=("fc", "mean"))
    r["fbin"] = pd.cut(r.fc, [-0.1, 0, 2, 5, 10, 21])
    out["bins_h5"] = r.groupby("fbin").agg(n=("ex", "size"), mean_ex=("ex", "mean"), sd=("ex", "std"))
    r["rbin"] = pd.qcut(r.ratio, 5, duplicates="drop")
    out["ratio_quintiles_h5"] = r.groupby("rbin").agg(n=("ex", "size"), mean_ex=("ex", "mean"))
    return out
