def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    drift = {}
    for coin, wins in data["bars"].items():
        for h in (1, 3, 5, 10):
            rs = []
            for w, b in wins.items():
                c = b["close"].values
                idx = np.arange(0, len(c) - h, h)
                rs += list(c[idx + h] / c[idx] - 1)
            drift[(coin, h)] = np.mean(rs) if rs else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]
            r = c.pct_change()
            sw = r.rolling(30).std() * np.sqrt(14)
            z = (c / c.shift(14) - 1) / sw
            lo = c.rolling(14).min()
            up = (c / lo - 1) / sw
            r1 = r / r.rolling(30).std()
            ts = pd.to_datetime(b["timestamp"])
            reg = (b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")
            for i in range(len(b)):
                if not reg.iloc[i] or np.isnan(z.iloc[i]):
                    continue
                d = {"coin": coin, "win": w, "off": i % 5, "year": ts.iloc[i].year, "z": z.iloc[i],
                     "up": up.iloc[i], "r1": r1.iloc[i], "fc": b.loc[i, "forecast"]}
                for h in (1, 3, 5, 10):
                    d[f"f{h}"] = (c.iloc[i + h] / c.iloc[i] - 1 - drift[(coin, h)]) if i + h < len(b) else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {"n_all_bars": len(df), "n_grid0": int((df.off == 0).sum())}
    def summ(g):
        res = {"n": len(g)}
        for h in (1, 3, 5, 10):
            x = g[f"f{h}"].dropna()
            res[f"m{h}"] = x.mean()
            res[f"t{h}"] = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
        return pd.Series(res)
    # each grid offset separately: slope of f5 on z (rises) and on z (all)
    sl = {}
    for o in range(5):
        g = df[(df.off == o)]
        for name, s in (("rise", g[g.z > 0]), ("fall", g[g.z < 0]), ("all", g)):
            x = s[["z", "f5"]].dropna()
            lr = stats.linregress(x["z"], x["f5"])
            sl[f"o{o}_{name}"] = pd.Series({"n": len(x), "slope": lr.slope, "t": lr.slope / lr.stderr,
                                            "mean_f5": x["f5"].mean()})
    out["slopes_by_offset_h5"] = pd.DataFrame(sl).T
    bins = [-10, -1.5, -0.75, 0, 0.5, 1, 1.5, 10]
    df["zb"] = pd.cut(df["z"], bins)
    out["z_bins_all_bars_overlapping"] = df.groupby("zb").apply(summ)
    df["upb"] = pd.qcut(df["up"], 5)
    out["rise_from_14d_low_bins"] = df.groupby("upb").apply(summ)
    df["r1b"] = pd.cut(df["r1"], [-20, -2, -1, 0, 1, 2, 20])
    out["one_day_move_bins"] = df.groupby("r1b").apply(summ)
    out["mean_by_coin_allbars"] = df.groupby("coin").apply(summ)
    out["share_up_f5"] = float((df["f5"] + 0 > 0).mean())
    return out
