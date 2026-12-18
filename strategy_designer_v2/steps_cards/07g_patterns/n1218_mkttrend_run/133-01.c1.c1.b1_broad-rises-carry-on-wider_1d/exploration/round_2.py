def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = b[[k for k in b.columns if k.startswith("other_close_")]].astype(float)
            lo = np.log(oc).diff()
            lc = np.log(c).diff()
            mkt1 = lo.mean(axis=1)
            mkt3 = mkt1.rolling(3).sum()
            o3 = np.log(oc).diff(3)
            n = o3.notna().sum(axis=1)
            breadth = ((o3 > 0).sum(axis=1) - (o3 < 0).sum(axis=1)) / n.replace(0, np.nan)
            own3 = np.log(c).diff(3)
            fwd = c.shift(-H) / c - 1
            mfwd = np.exp(mkt1.shift(-1).rolling(H).sum().shift(-(H - 1))) - 1
            sd1 = lc.rolling(60, min_periods=20).std()
            mktsd = mkt3.abs().rolling(60, min_periods=20).mean()
            rel1 = lc - mkt1
            relz1 = rel1 / rel1.rolling(60, min_periods=20).std()
            d = pd.DataFrame({
                "coin": coin, "win": w, "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "mkt3": mkt3, "breadth": breadth, "own3": own3, "fwd": fwd, "mfwd": mfwd,
                "gapz": (mkt3 - own3) / (sd1 * np.sqrt(3)), "mktz": mkt3 / mktsd,
                "z1": lc / sd1, "relz1": relz1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
            })
            rows.append(d.iloc[::H])
    D = pd.concat(rows).replace([np.inf, -np.inf], np.nan).dropna(subset=["fwd", "mfwd", "mktz", "gapz", "z1", "relz1"])
    D["ex"] = D["fwd"] - D.groupby("coin")["fwd"].transform("mean")
    D["rel"] = D["fwd"] - D["mfwd"]
    D["wn"] = D["win"].str[1:].astype(int)
    D["half"] = np.where(D["wn"] <= 12, "w1-12", "w13-18")
    out = {}

    def tday(s, days):
        dev = (s - s.mean()).groupby(days).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / len(s)
        return s.mean() / se if se > 0 else np.nan, G

    def tab(df, key, vals=("ex", "rel")):
        res = []
        for g, sub in df.groupby(key, observed=True):
            if len(sub) < 10: continue
            row = {"grp": str(g), "n": len(sub)}
            for v in vals:
                t, G = tday(sub[v], sub["day"])
                row[v + "_mean%"] = round(100 * sub[v].mean(), 3)
                row[v + "_t"] = round(t, 2)
            row["days"] = G
            res.append(row)
        return pd.DataFrame(res)

    out["spearman signed gapz vs rel*sign(mkt)"] = str(stats.spearmanr(D["gapz"] * np.sign(D["mkt3"]), D["rel"] * np.sign(D["mkt3"])))
    D["mq"] = pd.qcut(D["mktz"], 10, labels=False)
    out["market z decile"] = tab(D, "mq", ("ex", "rel", "mfwd"))
    top = D[D["mq"] >= 8]
    out["top market z (2 deciles) by half"] = tab(top, "half")
    out["top market z by coin"] = tab(top, "coin")
    out["top market z by trend"] = tab(top, "trend")
    D["rq"] = pd.qcut(D["relz1"], 10, labels=False)
    out["own 1d move vs market, z decile"] = tab(D, "rq")
    lowr = D[D["rq"] == 0]
    out["lowest rel-move decile by half"] = tab(lowr, "half")
    out["lowest rel-move decile by trend"] = tab(lowr, "trend")
    out["lowest rel-move decile by agitation"] = tab(lowr, "agit")
    # laggard in broad up markets, within top market deciles
    t2 = top.copy()
    out["top market z: gap tercile"] = tab(t2, pd.qcut(t2["gapz"], 3, labels=False))
    # book's largest days
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            dd.append(x.assign(coin=coin, win=w))
    DD = pd.concat(dd)
    bk = DD.groupby(["win", "day"])[["book_return", "coin_return"]].mean().dropna()
    bk["q"] = pd.qcut(bk["book_return"], 20, labels=False)
    bk["next_coin"] = bk.groupby(level=0)["coin_return"].shift(-1)
    bk["prev_coin"] = bk.groupby(level=0)["coin_return"].shift(1)
    out["book days by ventile (ends)"] = bk[bk["q"].isin([0, 1, 18, 19])].groupby("q")[["book_return", "coin_return", "prev_coin", "next_coin"]].mean().round(4)
    return out
