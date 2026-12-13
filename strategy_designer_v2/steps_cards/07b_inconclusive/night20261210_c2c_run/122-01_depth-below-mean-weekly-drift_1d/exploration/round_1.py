def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    hs = [1, 3, 7, 14, 21]
    drift = {}
    for coin, wins in bars.items():
        allr = {h: [] for h in hs}
        for w, b in wins.items():
            c = b["close"].values
            n = len(c)
            for h in hs:
                for i in range(0, n - h, h):
                    allr[h].append(c[i + h] / c[i] - 1)
        drift[coin] = {h: (np.mean(allr[h]) if allr[h] else np.nan) for h in hs}
        for w, b in wins.items():
            c = b["close"].values
            n = len(c)
            s = pd.Series(c)
            sma = s.rolling(200, min_periods=200).mean().values
            reg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            f = b["forecast"].values
            r5 = s.pct_change(5).values
            for i in range(0, n - 7, 7):
                if not reg[i] or not (f[i] < 0):
                    continue
                d = {"coin": coin, "win": w, "year": pd.Timestamp(b["timestamp"].iloc[i]).year,
                     "f": f[i], "ret5": r5[i],
                     "depth": (c[i] / sma[i] - 1) if not np.isnan(sma[i]) else np.nan}
                for h in hs:
                    if i + h < n:
                        d["x%d" % h] = c[i + h] / c[i] - 1 - drift[coin][h]
                        d["t%d" % h] = c[i + h] / c[i] - 1
                d["d1to7"] = c[i + 7] / c[i + 1] - 1 if i + 7 < n else np.nan
                rows.append(d)
    df = pd.DataFrame(rows)
    out = {}
    out["n_cases"] = len(df)

    def tt(x):
        x = pd.Series(x).dropna()
        return pd.Series({"n": len(x), "mean": x.mean(),
                          "t": x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan})

    out["by_horizon_excess"] = pd.DataFrame({h: tt(df["x%d" % h]) for h in hs if "x%d" % h in df}).T
    out["by_horizon_total"] = pd.DataFrame({h: tt(df["t%d" % h]) for h in hs if "t%d" % h in df}).T
    out["day1_vs_days2to7"] = pd.DataFrame({"day1": tt(df["t1"]), "d2to7": tt(df["d1to7"])}).T
    df["fq"] = pd.qcut(df["f"], 4, labels=["deepest", "q2", "q3", "shallow"])
    out["by_forecast_quartile_x7"] = df.groupby("fq")["x7"].apply(tt).unstack()
    out["by_forecast_quartile_x14"] = df.groupby("fq")["x14"].apply(tt).unstack()
    out["by_coin_x7"] = df.groupby("coin")["x7"].apply(tt).unstack()
    out["by_year_x7"] = df.groupby("year")["x7"].apply(tt).unstack()
    out["by_window_x7"] = df.groupby("win")["x7"].apply(tt).unstack()
    d2 = df.dropna(subset=["ret5", "x7"])
    d2["r5q"] = pd.qcut(d2["ret5"], 3, labels=["fell", "mid", "rose"])
    out["by_last5d_return_x7"] = d2.groupby("r5q")["x7"].apply(tt).unstack()
    d3 = df.dropna(subset=["depth", "x7"])
    if len(d3) > 10:
        lr = stats.linregress(d3["depth"], d3["x7"])
        out["slope_x7_on_raw_depth"] = pd.Series({"slope": lr.slope, "t": lr.slope / lr.stderr, "n": len(d3)})
        d3["dq"] = pd.qcut(d3["depth"], 4, labels=["deepest", "q2", "q3", "shallowest"])
        out["by_raw_depth_x7"] = d3.groupby("dq")["x7"].apply(tt).unstack()
    return out
