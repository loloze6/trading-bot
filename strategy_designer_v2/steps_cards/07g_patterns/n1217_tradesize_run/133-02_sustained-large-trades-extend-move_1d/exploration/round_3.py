def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    allrows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 40: continue
            c = b["close"].astype(float)
            vol = b["volume"].astype(float); tcnt = b["trade_count"].replace(0, np.nan).astype(float)
            size = vol / tcnt
            ts = size / size.rolling(30).mean()
            tc = tcnt / tcnt.rolling(30).mean()
            r1 = c.pct_change(); vol20 = r1.rolling(20).std()
            r3 = c / c.shift(3) - 1
            ts3 = np.log(ts).rolling(3).mean(); tc3 = np.log(tc).rolling(3).mean()
            d = pd.DataFrame({"coin": coin, "w": w, "wn": int(w[1:]), "pos": np.arange(len(b)),
                              "lts": np.log(ts), "ltc": np.log(tc), "lts3": ts3, "ltc3": tc3,
                              "r3": r3, "r3z": r3 / (vol20 * np.sqrt(3)), "usd5": vol20 * np.sqrt(5),
                              "fwd5": c.shift(-5) / c - 1,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str)})
            allrows.append(d)
    A = pd.concat(allrows, ignore_index=True)

    def tstat(x, days):
        x = pd.Series(np.asarray(x, float)); dd = pd.Series(np.asarray(days))
        m = x.mean(); S = (x - m).groupby(dd).sum()
        se = np.sqrt((S ** 2).sum()) / len(x)
        return m / se if se > 0 else np.nan

    res = {}
    out = []; byw = []
    for off in range(5):
        G = A[(A["pos"] - off) % 5 == 0].copy()
        G["ex"] = G["fwd5"] - G["coin"].map(A[A["pos"] % 5 == 0].groupby("coin")["fwd5"].mean())
        G["sig"] = np.sign(G["r3"]) * G["ex"]
        G = G.dropna(subset=["sig", "lts", "ltc", "r3z", "lts3", "ltc3"])
        lo, hi = G["sig"].quantile([0.02, 0.98]); G["sigw"] = G["sig"].clip(lo, hi)
        G["str"] = G["sigw"] / G["usd5"]
        row = {"off": off, "n": len(G)}
        for nm, x in [("-lts", -G["lts"]), ("ltc", G["ltc"]), ("crowd", G["ltc"] - G["lts"]),
                      ("crowd3", G["ltc3"] - G["lts3"]), ("-lts3", -G["lts3"])]:
            s = stats.linregress(x, G["sigw"])
            row[nm + " slope t"] = s.slope / s.stderr
        lowts = G[G["lts3"] < G["lts3"].quantile(0.2)]
        row["low ts3 q1 mean%"] = 100 * lowts["sigw"].mean()
        row["low ts3 q1 t"] = tstat(lowts["sigw"], lowts["day"])
        hits = G[G["lts3"] > G["lts3"].quantile(0.8)]
        row["high ts3 q5 mean%"] = 100 * hits["sigw"].mean()
        row["high ts3 q5 t"] = tstat(hits["sigw"], hits["day"])
        out.append(row)
        if off == 0:
            G["half"] = np.where(G["wn"] <= 14, "w<=14", "w15+")
            G["q"] = pd.qcut(-G["lts3"], 5, labels=False)
            res["off0: sigw by -ts3 quintile and half"] = G.groupby(["half", "q"]).apply(
                lambda g: pd.Series({"n": len(g), "mean%": 100 * g["sigw"].mean(), "t": tstat(g["sigw"], g["day"])}))
            res["off0: sigw by -ts3 quintile and agitation"] = G.groupby(["agit", "q"]).apply(
                lambda g: pd.Series({"n": len(g), "mean%": 100 * g["sigw"].mean(), "t": tstat(g["sigw"], g["day"])}))
    res["per grid offset: slopes and tails (winsorised)"] = pd.DataFrame(out)
    return res
