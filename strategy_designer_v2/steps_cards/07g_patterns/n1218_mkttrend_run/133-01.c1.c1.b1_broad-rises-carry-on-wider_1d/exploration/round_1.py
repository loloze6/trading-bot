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
            gap = mkt3 - own3
            fwd = c.shift(-H) / c - 1
            mfwd = np.exp(mkt1.shift(-1).rolling(H).sum().shift(-(H - 1))) - 1
            vol3 = lc.rolling(60, min_periods=20).std() * np.sqrt(3)
            mktsd = mkt3.abs().rolling(60, min_periods=20).mean()
            r1 = lc
            z1 = lc / lc.rolling(60, min_periods=20).std()
            d = pd.DataFrame({
                "coin": coin, "win": w, "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "mkt3": mkt3, "breadth": breadth, "own3": own3, "gap": gap, "fwd": fwd, "mfwd": mfwd,
                "vol3": vol3, "mktz": mkt3 / mktsd, "z1": z1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "pos": b["postRebalance_current_allocation"], "fc": b["forecast"],
            })
            d = d.iloc[::H]
            rows.append(d)
    D = pd.concat(rows).dropna(subset=["fwd", "gap", "mfwd"])
    D["ex"] = D["fwd"] - D.groupby("coin")["fwd"].transform("mean")
    D["rel"] = D["fwd"] - D["mfwd"]
    D["gapz"] = D["gap"] / D["vol3"]
    D["exs"] = D["ex"] * np.sign(D["mkt3"])
    out = {}

    def tday(s, days):
        dev = (s - s.mean()).groupby(days).sum()
        G = len(dev)
        se = np.sqrt((dev ** 2).sum() * G / (G - 1)) / len(s)
        return s.mean() / se if se > 0 else np.nan, G

    def tab(df, key, vals=("ex", "rel")):
        res = []
        for g, sub in df.groupby(key, observed=True):
            row = {"grp": str(g), "n": len(sub)}
            for v in vals:
                t, G = tday(sub[v], sub["day"])
                row[v + "_mean%"] = round(100 * sub[v].mean(), 3)
                row[v + "_t"] = round(t, 2)
            row["days"] = G
            res.append(row)
        return pd.DataFrame(res)

    # laggard: broad move (|breadth| high), gap in market direction
    D["sgap"] = D["gapz"] * np.sign(D["mkt3"])  # positive = coin behind market's direction
    D["gq"] = pd.qcut(D["sgap"], 5, labels=False)
    D["exsig"] = D["ex"] * np.sign(D["mkt3"])
    D["relsig"] = D["rel"] * np.sign(D["mkt3"])
    out["signed gap quintile (exsig/relsig in market dir)"] = tab(D, "gq", ("exsig", "relsig"))
    B = D[D["breadth"].abs() >= 0.5]
    out["broad moves only, signed gap quintile"] = tab(B, pd.qcut(B["sgap"], 5, labels=False), ("exsig", "relsig"))
    up = D[D["mkt3"] > 0]; dn = D[D["mkt3"] < 0]
    out["mkt up: gap quintile"] = tab(up, pd.qcut(up["gapz"], 5, labels=False))
    out["mkt down: gap quintile"] = tab(dn, pd.qcut(dn["gapz"], 5, labels=False))
    out["market z quintile"] = tab(D, pd.qcut(D["mktz"], 5, labels=False))
    out["by regime"] = tab(D, D["trend"].astype(str) + "_" + D["agit"].astype(str))
    out["own 1d z quintile"] = tab(D.dropna(subset=["z1"]), pd.qcut(D["z1"].dropna(), 5, labels=False))
    out["weekday"] = tab(D, D["day"].dt.weekday)
    out["vol quintile"] = tab(D.dropna(subset=["vol3"]), pd.qcut(D["vol3"].dropna(), 5, labels=False))
    out["own3 quintile"] = tab(D, pd.qcut(D["own3"], 5, labels=False))
    # corr of gapz with rel
    out["spearman gapz vs rel"] = str(stats.spearmanr(D["gapz"], D["rel"]))
    out["spearman gapz vs ex"] = str(stats.spearmanr(D["gapz"], D["ex"]))
    # book daily by regime
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            bb = data["bars"][coin][w]
            x = x.copy(); x["trend"] = bb["regime_trend"].values[: len(x)] if len(bb) == len(x) else np.nan
            dd.append(x.assign(coin=coin))
    DD = pd.concat(dd)
    DD["prevtrend"] = DD.groupby("coin")["trend"].shift(1)
    out["book vs coin daily by prev trend"] = DD.groupby("prevtrend")[["book_return", "coin_return"]].agg(["mean", "count"]).round(5)
    return out
