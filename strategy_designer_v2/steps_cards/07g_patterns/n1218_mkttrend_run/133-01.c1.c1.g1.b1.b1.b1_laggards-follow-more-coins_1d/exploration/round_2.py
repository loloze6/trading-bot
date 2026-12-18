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
            r1 = c.pct_change()
            vol = r1.rolling(30).std()
            mabs = mkt3.abs().shift(1).rolling(60, min_periods=20).mean()
            mz = mkt3 / mabs
            own10 = lc - lc.shift(10)
            mk10 = (np.log(O) - np.log(O.shift(10))).mean(axis=1)
            fwd = c.shift(-3) / c - 1
            ts = pd.to_datetime(b["timestamp"])
            bv = b["postRebalance_total_value"].astype(float)
            bret_next = bv.shift(-1) / bv - 1
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "day": ts.dt.floor("D"),
                               "wd": ts.dt.weekday, "year": ts.dt.year, "own3": own3, "mkt3": mkt3, "mz": mz,
                               "own10": own10, "mk10": mk10, "fwd": fwd, "r1": r1,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "fc": b["forecast"].astype(float), "vol": vol, "bret_next": bret_next})
            rows.append(df)
    D = pd.concat(rows)
    G = D[(D.pos % 3 == 0)].dropna(subset=["fwd", "own3", "mkt3"]).copy()
    drift = G.groupby("coin")["fwd"].mean()
    G["dev"] = G["fwd"] - G["coin"].map(drift)
    G["s"] = np.sign(G["mkt3"])
    G["gap"] = (G["own3"] - G["mkt3"]) * G["s"]
    G["lag"] = np.where(G["gap"] < 0, "laggard", "leader")
    G["sdev"] = G["dev"] * G["s"]
    G["reg"] = G["trend"].astype(str) + "_" + G["agit"].astype(str)
    G["mdir"] = np.where(G["s"] > 0, "up", "down")

    def ct(x, days):
        x = np.asarray(x, float); n = len(x)
        if n < 10: return np.nan
        m = x.mean(); s = pd.Series(x - m).groupby(np.asarray(days)).sum()
        Dn = len(s); se = np.sqrt((s ** 2).sum() * Dn / (Dn - 1)) / n
        return m / se

    def summ(g, col="sdev"):
        g = g.dropna(subset=[col])
        return pd.Series({"n": len(g), "days": g["day"].nunique(), "mean%": 100 * g[col].mean(),
                          "t": ct(g[col], g["day"])})

    out = {}
    L = G[G.lag == "laggard"]
    out["lag_reg_mdir"] = L.groupby(["reg", "mdir"]).apply(summ).round(3)
    # raw forward (unsigned dev) by regime and market direction, all coins
    G["udev"] = G["dev"]
    out["raw_dev_by_reg_mdir"] = G.groupby(["reg", "mdir"]).apply(lambda g: summ(g, "udev")).round(3)
    # graded: market z quintile x laggard within rising
    R = L[L.trend == "rising"].copy()
    R["mzq"] = pd.qcut(R["mz"].abs(), 4, labels=False, duplicates="drop")
    out["rising_laggard_by_mzq"] = R.groupby("mzq").apply(summ).round(3)
    # 10-day market move: coin lag over 10 days
    G10 = G.dropna(subset=["own10", "mk10"]).copy()
    G10["s10"] = np.sign(G10["mk10"])
    G10["gap10"] = (G10["own10"] - G10["mk10"]) * G10["s10"]
    G10["sdev10"] = G10["dev"] * G10["s10"]
    G10["g10q"] = pd.qcut(G10["gap10"], 5, labels=False, duplicates="drop")
    out["gap10_q_signed_by_mkt10"] = G10.groupby("g10q").apply(lambda g: summ(g, "sdev10")).round(3)
    # weekday of all bars daily return (dev of 1d return from coin mean)
    D2 = D.dropna(subset=["r1"]).copy()
    D2["r1d"] = D2["r1"] - D2.groupby("coin")["r1"].transform("mean")
    out["weekday_1d"] = D2.groupby("wd").apply(lambda g: summ(g, "r1d")).round(3)
    # volatility level: all grid cases, 3d dev by vol quintile
    G["vq"] = pd.qcut(G["vol"], 5, labels=False, duplicates="drop")
    out["dev_by_volq"] = G.groupby("vq").apply(lambda g: summ(g, "udev")).round(3)
    # book: daily returns, the market state the day before the largest gains / losses
    B = D.dropna(subset=["bret_next"])
    B = B[B.fc != 0]
    B["bq"] = pd.qcut(B["bret_next"], 10, labels=False, duplicates="drop")
    out["book_deciles_state"] = B.groupby("bq").agg(n=("bret_next", "size"), ret=("bret_next", "mean"),
                                                    mz=("mz", "mean"), gap=("own3", "mean"),
                                                    vol=("vol", "mean"), up=("mkt3", lambda x: (x > 0).mean())).round(4)
    return out
