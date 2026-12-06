def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    H = [5, 10, 20]
    # coin mean returns per horizon over all windows (non-overlapping grid)
    means = {}
    for c, ws in bars.items():
        for h in H:
            r = []
            for w, df in ws.items():
                cl = df["close"].values
                for i in range(0, len(cl) - h, h):
                    r.append(cl[i + h] / cl[i] - 1)
            means[(c, h)] = np.mean(r) if r else np.nan
    for c, ws in bars.items():
        for w, df in ws.items():
            df = df.reset_index(drop=True)
            cl = df["close"].values
            up = (df["close"].diff() > 0).astype(float)
            up[df["close"].diff().isna()] = np.nan
            s20 = up.rolling(20).mean()
            s90 = up.rolling(90).mean()
            raw = (s20 - s90).values
            past20 = df["close"] / df["close"].shift(20) - 1
            # mean size of up days over 20 days
            ret = df["close"].pct_change()
            rc = ((df["regime_trend"] == "rising") & (df["regime_agitation"] == "calm")).values
            n = len(df)
            for i in range(0, n, 10):
                rec = {"coin": c, "win": w, "i": i, "rc": rc[i], "raw": raw[i],
                       "fc": df["forecast"].iloc[i], "past20": past20.iloc[i],
                       "year": pd.Timestamp(df["timestamp"].iloc[i]).year}
                for h in H:
                    if i + h < n:
                        rec[f"f{h}"] = cl[i + h] / cl[i] - 1 - means[(c, h)]
                    else:
                        rec[f"f{h}"] = np.nan
                rows.append(rec)
    g = pd.DataFrame(rows)
    rcg = g[g.rc]
    out = {}
    def slope(d, x, y):
        d = d[[x, y]].dropna()
        if len(d) < 10: return pd.Series({"n": len(d), "slope": np.nan, "t": np.nan})
        r = stats.linregress(d[x], d[y])
        return pd.Series({"n": len(d), "slope": r.slope, "t": r.slope / r.stderr})
    tab = []
    for h in H:
        for x in ["fc", "raw"]:
            s = slope(rcg, x, f"f{h}"); s["h"] = h; s["x"] = x; tab.append(s)
    # all regimes for comparison
    for h in H:
        s = slope(g, "raw", f"f{h}"); s["h"] = h; s["x"] = "raw_allregimes"; tab.append(s)
    out["slopes_by_h"] = pd.DataFrame(tab)
    out["by_coin_raw_f10"] = rcg.groupby("coin").apply(lambda d: slope(d, "raw", "f10"))
    out["by_year_raw_f10"] = rcg.groupby("year").apply(lambda d: slope(d, "raw", "f10"))
    d = rcg.dropna(subset=["raw", "f10"]).copy()
    d["q"] = pd.qcut(d["raw"], 5, labels=False, duplicates="drop")
    out["quintiles_raw_f10"] = d.groupby("q").agg(n=("f10", "size"), raw=("raw", "mean"),
                                                  f10=("f10", "mean"), f20=("f20", "mean"),
                                                  f5=("f5", "mean"), past20=("past20", "mean"))
    # past20 quintiles
    d2 = rcg.dropna(subset=["past20", "f10"]).copy()
    d2["q"] = pd.qcut(d2["past20"], 5, labels=False, duplicates="drop")
    out["quintiles_past20_f10"] = d2.groupby("q").agg(n=("f10", "size"), past20=("past20", "mean"),
                                                      f10=("f10", "mean"), raw=("raw", "mean"))
    out["corr_raw_past20"] = float(rcg[["raw", "past20"]].dropna().corr().iloc[0, 1])
    # sign split
    out["pos_vs_neg_raw_f10"] = rcg.dropna(subset=["raw","f10"]).groupby(rcg["raw"] > 0)["f10"].agg(["size", "mean", "std"])
    return out
