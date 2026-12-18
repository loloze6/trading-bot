def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            oc = [c for c in b.columns if c.startswith("other_close_")]
            O = b[oc].astype(float)
            r = b["close"].pct_change()
            orr = O.pct_change()
            mkt = orr.mean(axis=1, skipna=True)
            mkt2 = (O / O.shift(2) - 1).mean(axis=1)
            disp = orr.std(axis=1)
            f1 = b["close"].shift(-1) / b["close"] - 1
            f2 = b["close"].shift(-2) / b["close"] - 1
            d = pd.DataFrame({"coin": coin, "w": w, "ts": b["timestamp"].values, "r": r.values, "mkt": mkt.values,
                              "mkt2": mkt2.values, "disp": disp.values,
                              "gap": (r - mkt).values, "f1": f1.values, "f2": f2.values,
                              "ag": b["regime_agitation"].values, "tr": b["regime_trend"].values,
                              "g2": (np.arange(len(b)) % 2 == 0)})
            # coin's own 20d vol of daily returns (known at close)
            d["vol20"] = r.rolling(20, min_periods=15).std().values
            # market 20d vol
            d["mvol20"] = mkt.rolling(20, min_periods=15).std().values
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    mean_c = D.groupby("coin")["r"].mean()
    D["ex1"] = D["f1"] - D["coin"].map(mean_c)
    D["ex2"] = D["f2"] - 2 * D["coin"].map(mean_c)
    D = D.dropna(subset=["mkt", "ex1"])
    D["wn"] = D["w"].str[1:].astype(int)

    def tstat(g, col="ex1"):
        g = g.dropna(subset=[col])
        s = g.groupby("ts")[col].sum()
        return pd.Series({"mean_bps": g[col].mean() * 1e4, "n": len(g), "days": len(s),
                          "t": s.sum() / np.sqrt((s ** 2).sum()) if len(s) > 1 else np.nan})
    out = {}
    D["md"] = pd.qcut(D["mkt"], 10, labels=False)
    out["ex1 by market decile"] = D.groupby("md").apply(tstat)
    # standardised market move (by market's own 20d vol)
    D["mz"] = D["mkt"] / D["mvol20"]
    Dz = D.dropna(subset=["mz"]).copy()
    Dz["mzq"] = pd.qcut(Dz["mz"], 10, labels=False)
    out["ex1 by mkt z decile"] = Dz.groupby("mzq").apply(tstat)
    low = D[D["md"] <= 1].copy()
    out["mkt bottom 20%: by window group"] = low.groupby(pd.cut(low["wn"], [0, 6, 12, 18])).apply(tstat)
    out["mkt bottom 20%: by agitation"] = low.groupby("ag").apply(tstat)
    out["mkt bottom 20%: by trend"] = low.groupby("tr").apply(tstat)
    low["gt"] = pd.qcut(low["gap"], 3, labels=False)
    out["mkt bottom 20%: by gap tercile"] = low.groupby("gt").apply(tstat)
    low["dt"] = pd.qcut(low["disp"], 3, labels=False)
    out["mkt bottom 20%: by dispersion tercile"] = low.groupby("dt").apply(tstat)
    out["mkt bottom 20%: 2-day ex (grid2)"] = tstat(low[low["g2"]], "ex2")
    # spearman of mkt fall vs ex1 among market-down days
    dn = D[D["mkt"] < 0]
    out["spearman -mkt vs ex1 on down days"] = float(pd.Series(-dn["mkt"].values).corr(pd.Series(dn["ex1"].values), method="spearman"))
    D2 = D.dropna(subset=["mkt2"]).copy()
    D2["m2q"] = pd.qcut(D2["mkt2"], 5, labels=False)
    out["ex1 by 2d market quintile"] = D2.groupby("m2q").apply(tstat)
    # big up days: next day
    out["mkt top decile: by agitation"] = D[D["md"] == 9].groupby("ag").apply(tstat)
    return out
