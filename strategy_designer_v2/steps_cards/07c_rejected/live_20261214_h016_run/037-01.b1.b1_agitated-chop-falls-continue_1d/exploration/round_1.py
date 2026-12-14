def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    drift = {}
    sd = {}
    for coin, wins in bars.items():
        for H in (3, 5, 10, 20):
            g = []
            for w, df in wins.items():
                c = df["close"].values
                idx = np.arange(0, len(c) - H, H)
                g.extend(list(c[idx + H] / c[idx] - 1))
            drift[(coin, H)] = np.mean(g) if g else np.nan
            sd[(coin, H)] = np.std(g, ddof=1) if len(g) > 1 else np.nan
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df["close"]
            r = c.pct_change()
            vol20 = r.rolling(20).std()
            ret5 = c / c.shift(5) - 1
            z5 = ret5 / (vol20 * np.sqrt(5))
            ret20 = c / c.shift(20) - 1
            ca = (df["regime_trend"] == "choppy") & (df["regime_agitation"] == "agitated")
            yr = pd.to_datetime(df["timestamp"]).dt.year
            n = len(df)
            for i in range(0, n, 10):  # 10-bar grid
                if not ca.iloc[i] or np.isnan(z5.iloc[i]) or np.isnan(ret20.iloc[i]):
                    continue
                rec = dict(coin=coin, win=w, year=yr.iloc[i], z5=z5.iloc[i], ret20=ret20.iloc[i])
                for H in (3, 5, 10, 20):
                    if i + H < n:
                        rec[f"f{H}"] = c.iloc[i + H] / c.iloc[i] - 1 - drift[(coin, H)]
                        rec[f"s{H}"] = rec[f"f{H}"] / sd[(coin, H)]
                    else:
                        rec[f"f{H}"] = np.nan
                rows.append(rec)
    d = pd.DataFrame(rows)
    out = {}
    out["n_choppy_agitated_grid"] = len(d)
    d["z5bin"] = pd.cut(d["z5"], [-10, -1.5, -0.75, 0, 0.75, 1.5, 10])
    d["r20neg"] = d["ret20"] < 0
    def summ(g):
        res = {}
        for H in (3, 5, 10, 20):
            x = g[f"f{H}"].dropna()
            res[f"n{H}"] = len(x)
            res[f"mean{H}%"] = round(100 * x.mean(), 2) if len(x) else np.nan
            res[f"t{H}"] = round(x.mean() / (x.std(ddof=1) / np.sqrt(len(x))), 2) if len(x) > 2 else np.nan
        return pd.Series(res)
    out["by_z5bin_x_r20neg"] = d.groupby(["r20neg", "z5bin"], observed=True).apply(summ)
    out["by_z5bin_all"] = d.groupby("z5bin", observed=True).apply(summ)
    # slopes
    sl = {}
    for sub, name in [(d, "all"), (d[d.r20neg], "r20neg"), (d[d.z5 < 0], "z5neg"), (d[(d.z5 < 0) & d.r20neg], "both")]:
        for H in (3, 5, 10, 20):
            s = sub[["z5", f"f{H}"]].dropna()
            if len(s) > 5:
                lr = stats.linregress(s["z5"], s[f"f{H}"])
                sl[(name, H)] = (len(s), round(lr.slope * 100, 3), round(lr.slope / lr.stderr, 2))
    out["slope_excess_on_z5"] = pd.DataFrame(sl, index=["n", "slope%", "t"]).T
    # ret20 in swing units bins
    d["r20bin"] = pd.qcut(d["ret20"], 5)
    out["by_ret20_quintile"] = d.groupby("r20bin", observed=True).apply(summ)
    dd = d[(d.z5 < 0) & d.r20neg]
    out["case_by_coin"] = dd.groupby("coin").apply(summ)[["n10", "mean10%", "t10", "mean5%", "t5"]]
    out["case_by_year"] = dd.groupby("year").apply(summ)[["n10", "mean10%", "t10", "mean5%", "t5"]]
    out["all_ca_by_year"] = d.groupby("year").apply(summ)[["n10", "mean10%", "t10"]]
    return out
