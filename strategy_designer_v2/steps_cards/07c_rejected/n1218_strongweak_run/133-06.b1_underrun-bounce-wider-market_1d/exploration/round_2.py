def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [col for col in b.columns if col.startswith("other_close_")]
            O = b[oc].astype(float)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "fc": b["forecast"].astype(float)})
            df["own1"] = np.log(c / c.shift(1))
            df["mkt1"] = np.log(O / O.shift(1)).mean(axis=1)
            df["gap1"] = df["own1"] - df["mkt1"]
            sd = df["gap1"].rolling(60, min_periods=20).std().shift(1)
            df["z"] = df["gap1"] / sd
            for h in [1, 2, 3]:
                df[f"f{h}"] = c.shift(-h) / c - 1
                df[f"rel{h}"] = df[f"f{h}"] - (O.shift(-h) / O - 1).mean(axis=1)
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    def ct(x, val):
        s = x.groupby("day")[val].sum()
        n = x[val].count()
        m = x[val].mean()
        dev = (x[val] - m).groupby(x["day"]).sum()
        se = np.sqrt((dev**2).sum()) / n * np.sqrt(len(dev)/(len(dev)-1))
        return m, m/se, len(dev)
    res = []
    for h in [1, 2, 3]:
        G = D[D["pos"] % h == 0].copy()
        G["ex"] = G[f"f{h}"] - G.groupby("coin")[f"f{h}"].transform("mean")
        G = G.dropna(subset=["z", "ex", f"rel{h}"])
        G["dec"] = pd.qcut(G["z"], 10, labels=False)
        for d, x in G.groupby("dec"):
            m, t, nd = ct(x, "ex"); mr, tr, _ = ct(x, f"rel{h}")
            res.append({"h": h, "dec": d, "n": len(x), "z_mean": x["z"].mean(), "ex%": 100*m, "t": t,
                        "rel%": 100*mr, "t_rel": tr})
    out["deciles_z"] = pd.DataFrame(res).round(3)
    # graded slopes, lag side and lead side, h=1 and 2, clustered by day via day-level regression approx
    sl = []
    for h in [1, 2]:
        G = D[D["pos"] % h == 0].copy()
        G["ex"] = G[f"f{h}"] - G.groupby("coin")[f"f{h}"].transform("mean")
        G = G.dropna(subset=["z", "ex"])
        for side, x in [("lag", G[G["z"] < 0]), ("lead", G[G["z"] > 0])]:
            x = x.copy(); x["w"] = x["z"].abs()
            x["wx"] = x["w"] * x["ex"]
            m = x["wx"].sum() / x["w"].sum()
            dev = (x["w"] * (x["ex"] - m)).groupby(x["day"]).sum()
            se = np.sqrt((dev**2).sum()) / x["w"].sum()
            sl.append({"h": h, "side": side, "n": len(x), "wmean_ex%": 100*m, "t": m/se,
                       "rho_absz_ex": stats.spearmanr(x["w"], x["ex"])[0]})
        # absolute gap
        x = G.copy(); x["a"] = x["z"].abs()
        sl.append({"h": h, "side": "abs", "n": len(x), "wmean_ex%": np.nan, "t": np.nan,
                   "rho_absz_ex": stats.spearmanr(x["a"], x["ex"])[0]})
    out["sides"] = pd.DataFrame(sl).round(4)
    # h=1 lag side by regime, by year, and with market's day direction
    G = D.dropna(subset=["z", "f1"]).copy()
    G["ex"] = G["f1"] - G.groupby("coin")["f1"].transform("mean")
    L = G[G["z"] < -1].copy()
    def s(x):
        if len(x) < 20: return pd.Series({"n": len(x)})
        m, t, nd = ct(x, "ex"); mr, tr, _ = ct(x, "rel1")
        return pd.Series({"n": len(x), "ex%": 100*m, "t": t, "rel%": 100*mr, "t_rel": tr})
    out["lag_z<-1_h1_by_regime"] = L.groupby(["trend", "agit"]).apply(s).round(3)
    out["lag_z<-1_h1_by_year"] = L.groupby("year").apply(s).round(3)
    L["mkt_dir"] = np.where(L["mkt1"] > 0, "mkt_up", "mkt_down")
    L["own_dir"] = np.where(L["own1"] > 0, "own_up", "own_down")
    out["lag_z<-1_h1_by_mkt_own"] = L.groupby(["mkt_dir", "own_dir"]).apply(s).round(3)
    H = G[G["z"] > 1].copy()
    H["mkt_dir"] = np.where(H["mkt1"] > 0, "mkt_up", "mkt_down")
    H["own_dir"] = np.where(H["own1"] > 0, "own_up", "own_down")
    out["lead_z>1_h1_by_mkt_own"] = H.groupby(["mkt_dir", "own_dir"]).apply(s).round(3)
    return out
