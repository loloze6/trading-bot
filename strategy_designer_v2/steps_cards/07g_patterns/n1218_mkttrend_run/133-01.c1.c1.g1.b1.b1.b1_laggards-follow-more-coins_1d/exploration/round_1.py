def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [col for col in b.columns if col.startswith("other_close_")]
            O = b[oc].astype(float)
            lc = np.log(c)
            own3 = lc - lc.shift(3)
            omove = np.log(O) - np.log(O.shift(3))
            mkt3 = omove.mean(axis=1, skipna=True)
            breadth = (np.sign(omove).mul(np.sign(mkt3), axis=0) > 0).sum(axis=1) / omove.notna().sum(axis=1)
            r1 = c.pct_change()
            vol = r1.rolling(30).std()
            mabs = mkt3.abs().shift(1).rolling(60, min_periods=20).mean()
            mz = mkt3 / mabs
            fwd = c.shift(-3) / c - 1
            ofwd = (np.log(O.shift(-3)) - np.log(O)).mean(axis=1)
            fl = np.log(c.shift(-3) / c)
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "day": ts.dt.floor("D"),
                               "wd": ts.dt.weekday, "year": ts.dt.year, "own3": own3, "mkt3": mkt3, "mz": mz,
                               "breadth": breadth, "fwd": fwd, "rel": fl - ofwd, "trend": b["regime_trend"],
                               "agit": b["regime_agitation"], "fc": b["forecast"], "vol": vol,
                               "alloc": b["postRebalance_current_allocation"]})
            rows.append(df)
    D = pd.concat(rows)
    G = D[(D.pos % 3 == 0)].dropna(subset=["fwd", "own3", "mkt3"]).copy()
    drift = G.groupby("coin")["fwd"].mean()
    G["dev"] = G["fwd"] - G["coin"].map(drift)
    G["s"] = np.sign(G["mkt3"])
    G["gap"] = (G["own3"] - G["mkt3"]) * G["s"]
    G["lag"] = np.where(G["gap"] < 0, "laggard", "leader")
    G["sdev"] = G["dev"] * G["s"]
    G["srel"] = G["rel"] * G["s"]
    G["reg"] = G["trend"].astype(str) + "_" + G["agit"].astype(str)

    def ct(x, days):
        x = np.asarray(x); n = len(x)
        if n < 10: return np.nan
        m = x.mean(); s = pd.Series(x - m).groupby(np.asarray(days)).sum()
        Dn = len(s); se = np.sqrt((s ** 2).sum() * Dn / (Dn - 1)) / n
        return m / se

    def summ(g, col="sdev"):
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean%": 100 * g[col].mean(),
                          "t": ct(g[col], g["day"]), "rel%": 100 * g["srel"].mean(), "t_rel": ct(g["srel"], g["day"])})

    out = {}
    out["by_regime_lag"] = G.groupby(["reg", "lag"]).apply(summ).round(3)
    out["by_trend_lag"] = G.groupby(["trend", "lag"]).apply(summ).round(3)
    G["mzq"] = pd.qcut(G["mz"].abs(), 5, labels=False, duplicates="drop")
    out["laggard_by_mz_q"] = G[G.lag == "laggard"].groupby("mzq").apply(summ).round(3)
    G["mdir"] = np.where(G["s"] > 0, "mkt_up", "mkt_down")
    out["lag_by_mktdir"] = G.groupby(["mdir", "lag"]).apply(summ).round(3)
    G["bq"] = pd.qcut(G["breadth"], 4, labels=False, duplicates="drop")
    out["laggard_by_breadth"] = G[G.lag == "laggard"].groupby("bq").apply(summ).round(3)
    G["gq"] = pd.qcut(G["gap"], 5, labels=False, duplicates="drop")
    out["by_gap_q"] = G.groupby("gq").apply(summ).round(3)
    # own 3-day move reversal, signed by own move
    G["os"] = np.sign(G["own3"]); G["odev"] = G["dev"] * G["os"]
    G["oz"] = G["own3"].abs() / (G["vol"] * np.sqrt(3))
    G["ozq"] = pd.qcut(G["oz"], 5, labels=False, duplicates="drop")
    out["own_move_follow_by_size_q"] = G.groupby("ozq").apply(lambda g: summ(g, "odev")).round(3)
    out["own_move_follow_by_regime"] = G.groupby("reg").apply(lambda g: summ(g, "odev")).round(3)
    out["by_year_laggard_rising"] = G[(G.lag == "laggard") & (G.trend == "rising")].groupby("year").apply(summ).round(3)
    return out
