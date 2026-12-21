def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            o3 = O / O.shift(3) - 1
            valid = o3.notna().sum(axis=1)
            share = (o3 > 0).sum(axis=1) / valid.replace(0, np.nan)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "r3": c / c.shift(3) - 1, "share": share, "nvalid": valid,
                              "omean": o3.mean(axis=1),
                              "fc": b["forecast"].astype(float),
                              "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            for h in [5, 10]:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    for h in [5, 10]:
        g = D[(D["pos"] % h) == 0]
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(g.groupby("coin")[f"f{h}"].mean())

    def tcl(s, col):
        s = s.dropna(subset=[col])
        if len(s) < 5: return pd.Series({"mean%": np.nan, "t": np.nan, "n": len(s), "days": 0})
        m = s[col].mean(); dd = (s[col] - m).groupby(s["day"]).sum()
        se = np.sqrt((dd**2).sum()) / len(s)
        return pd.Series({"mean%": round(100*m, 3), "t": round(m/se, 2), "n": len(s), "days": s["day"].nunique()})

    out = {}
    for h in [5, 10]:
        g = D[((D["pos"] % h) == 0) & (D["trend"] == "choppy") & (D["r3"] > 0)].copy()
        g["short"] = -g[f"x{h}"]
        g["sb"] = pd.cut(g["share"], [-0.01, 0.5, 0.75, 0.9, 1.0], labels=["<=.5", ".5-.75", ".75-.9", ">.9"])
        out[f"choppy_coinup_short_by_share_h{h}"] = g.groupby("sb").apply(lambda s: tcl(s, "short"))
        gb = g[g["share"] > 0.5]
        out[f"choppy_broad_by_agit_h{h}"] = gb.groupby("agit").apply(lambda s: tcl(s, "short"))
        out[f"choppy_broad_by_window_h{h}"] = gb.groupby("win").apply(lambda s: tcl(s, "short"))
        gb = gb.dropna(subset=["short"])
        sl = stats.linregress(gb["share"], gb["short"])
        out[f"slope_short_on_share_h{h}"] = pd.Series({"slope": sl.slope, "t": sl.slope/sl.stderr, "n": len(gb)})
        # by coin's own 3d rise size (broad)
        gb2 = g[g["share"] > 0.75].copy()
        gb2["rb"] = pd.qcut(gb2["r3"], 2, labels=["small rise", "large rise"])
        out[f"choppy_share>.75_by_rise_h{h}"] = gb2.groupby("rb").apply(lambda s: tcl(s, "short"))
        # relative: coin rose more or less than others' mean
        gb2["rel"] = np.where(gb2["r3"] > gb2["omean"], "coin led", "coin lagged")
        out[f"choppy_share>.75_by_lead_h{h}"] = gb2.groupby("rel").apply(lambda s: tcl(s, "short"))
    # the book's own bars: forecast buckets on grid 5 in choppy
    g = D[((D["pos"] % 5) == 0) & (D["fc"] < 0)].copy()
    g["short"] = -g["x5"]
    g["fb"] = pd.qcut(g["fc"], 3, labels=["most short", "mid", "least short"], duplicates="drop")
    out["book_forecast_terciles_h5"] = g.groupby("fb").apply(lambda s: pd.concat([tcl(s, "short"), pd.Series({"mean_share": s["share"].mean()})]))
    out["book_bars_share_corr_forecast"] = pd.Series({"corr(fc,share)": g["fc"].corr(g["share"]), "n": len(g)})
    out["nvalid_dist"] = D.loc[D["trend"] == "choppy", "nvalid"].value_counts().sort_index()
    return out
