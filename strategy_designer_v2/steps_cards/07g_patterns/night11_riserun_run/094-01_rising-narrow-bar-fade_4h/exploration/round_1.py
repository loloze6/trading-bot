def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            if len(b) < 100: continue
            ts = pd.to_datetime(b["timestamp"], utc=True)
            rng = (b["high"] - b["low"]) / b["close"]
            ratio = (b["high"] - b["low"]) / (b["high"] - b["low"]).rolling(84, min_periods=42).mean()
            c = b["close"]
            fwd6 = c.shift(-6) / c - 1
            past6 = c / c.shift(6) - 1
            vol84 = c.pct_change().rolling(84, min_periods=42).std()
            past6z = past6 / (vol84 * np.sqrt(6))
            clv = ((b["close"] - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan))
            barret = c / b["open"] - 1
            barz = barret / vol84
            volrank = vol84.rolling(360, min_periods=120).rank(pct=True)
            df = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)), "hour": ts.dt.hour,
                               "wd": ts.dt.weekday, "year": ts.dt.year, "rising": (b["regime"] != "chop"),
                               "ratio": ratio, "fwd6": fwd6, "past6z": past6z, "clv": clv, "barz": barz,
                               "volrank": volrank, "day": ts.dt.floor("D"), "fc": b["forecast"]})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A = A.dropna(subset=["fwd6"])
    G = A[A["pos"] % 6 == 0].copy()
    drift = G.groupby("coin")["fwd6"].mean()
    A["ex"] = A["fwd6"] - A["coin"].map(drift)
    G["ex"] = G["fwd6"] - G["coin"].map(drift)

    def summ(df, key):
        def f(x):
            d = x.groupby("day")["ex"].sum()
            n = len(x); m = x["ex"].mean()
            t = d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) if len(d) > 2 else np.nan
            return pd.Series({"n": n, "mean_ex_%": 100 * m, "t_day": t})
        return df.groupby(key).apply(f)

    G["nq"] = G.groupby("coin")["ratio"].transform(lambda s: pd.qcut(s, 5, labels=False, duplicates="drop"))
    G["pz"] = pd.cut(G["past6z"], [-np.inf, -2, -1, 0, 1, 2, np.inf])
    G["bz"] = pd.cut(G["barz"], [-np.inf, -3, -1.5, 0, 1.5, 3, np.inf])
    G["vq"] = pd.cut(G["volrank"], [0, .2, .4, .6, .8, 1.0])
    G["cl"] = pd.cut(G["clv"], [-.01, .2, .4, .6, .8, 1.01])
    out = {}
    out["narrow_q x rising"] = summ(G, ["rising", "nq"])
    out["past6z x rising"] = summ(G, ["rising", "pz"])
    out["barz x rising"] = summ(G, ["rising", "bz"])
    out["volrank x rising"] = summ(G, ["rising", "vq"])
    out["clv(wide top20%) x rising"] = summ(G[G["nq"] == 4], ["rising", "cl"])
    out["year"] = summ(G, ["year"])
    # hour / weekday: bars of each hour, next-day return nonoverlapping per hour
    out["hour x rising"] = summ(A, ["rising", "hour"])
    out["weekday (hour0 bars)"] = summ(A[A["hour"] == 0], ["wd"])
    # book days
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["w"] = w; D.append(d)
    D = pd.concat(D)
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    br = D.dropna(subset=["book_return"])
    out["book by weekday"] = br.groupby("wd")["book_return"].agg(["mean", "count"]) * [100, 1]
    out["book by coin"] = br.groupby("coin").agg(mean_book=("book_return", "mean"), mean_coin=("coin_return", "mean"), n=("book_return", "count"))
    q = br["book_return"].quantile([.01, .99])
    out["coin ret on book worst1%/best1%"] = pd.DataFrame({
        "worst": br[br["book_return"] <= q.iloc[0]]["coin_return"].describe(),
        "best": br[br["book_return"] >= q.iloc[1]]["coin_return"].describe()})
    return out
