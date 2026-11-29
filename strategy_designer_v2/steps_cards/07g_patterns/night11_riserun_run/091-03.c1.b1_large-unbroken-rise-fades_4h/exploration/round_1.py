def explore(data):
    import numpy as np, pandas as pd
    rows = []
    hr = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            up = (r > 0).astype(int)
            dn = (r < 0).astype(int)
            g = (up != up.shift()).cumsum()
            ustreak = up.groupby(g).cumsum() * up
            g2 = (dn != dn.shift()).cumsum()
            dstreak = dn.groupby(g2).cumsum() * dn
            vol = r.abs().rolling(180, min_periods=60).mean()
            sd = r.rolling(180, min_periods=60).std()
            # streak gain
            start_close = c.shift(1).where(ustreak == 1).ffill()
            ugain = (c / start_close - 1).where(ustreak > 0, 0.0)
            dstart = c.shift(1).where(dstreak == 1).ffill()
            dloss = (c / dstart - 1).where(dstreak > 0, 0.0)
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "w": w,
                "fwd6": c.shift(-6) / c - 1,
                "fwd1": c.shift(-1) / c - 1,
                "r1z": r / sd, "r6z": (c / c.shift(6) - 1) / (sd * np.sqrt(6)),
                "r36z": (c / c.shift(36) - 1) / (sd * np.sqrt(36)),
                "ustreak": ustreak, "dstreak": dstreak,
                "ugz": ugain / vol, "dlz": dloss / vol,
                "fall": (b["regime"] == "unknown").astype(int),
                "sd": sd, "hour": ts.dt.hour, "wd": ts.dt.weekday,
                "rngz": ((b["high"] - b["low"]) / c) / vol,
                "clpos": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
            })
            d["pos"] = np.arange(len(d))
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    G = A[A["pos"] % 6 == 0].dropna(subset=["fwd6"]).copy()
    G["drift"] = G.groupby("coin")["fwd6"].transform("mean")
    G["ux"] = G["fwd6"] - G["drift"]
    G["sdq"] = G.groupby("coin")["sd"].transform(lambda s: pd.qcut(s.rank(method="first"), 3, labels=["lo", "mid", "hi"]))
    def agg(df, by):
        x = df.groupby(by)["ux"].agg(["mean", "std", "count"])
        x["t"] = x["mean"] / (x["std"] / np.sqrt(x["count"]))
        return x[["mean", "count", "t"]].round(5)
    out = {}
    G["us_b"] = G["ustreak"].clip(upper=5)
    G["ds_b"] = G["dstreak"].clip(upper=5)
    out["upstreak_by_fall"] = agg(G, ["fall", "us_b"])
    out["downstreak_by_fall"] = agg(G, ["fall", "ds_b"])
    for col in ["r1z", "r6z", "r36z", "rngz", "clpos"]:
        G[col + "_q"] = pd.qcut(G[col].rank(method="first"), 5, labels=False)
        out[col + "_quint_by_fall"] = agg(G.dropna(subset=[col]), ["fall", col + "_q"])
    out["vol_tercile_by_fall"] = agg(G.dropna(subset=["sdq"]), ["fall", "sdq"])
    out["r6z_q_by_vol_fall"] = agg(G[G.fall == 1].dropna(subset=["sdq"]), ["sdq", "r6z_q"])
    # hour effect on 1-bar returns, all bars
    A["drift1"] = A.groupby("coin")["fwd1"].transform("mean")
    A["u1"] = A["fwd1"] - A["drift1"]
    h = A.dropna(subset=["u1"]).groupby(["fall", "hour"])["u1"].agg(["mean", "std", "count"])
    h["t"] = h["mean"] / (h["std"] / np.sqrt(h["count"]))
    out["next_bar_by_hour"] = h[["mean", "count", "t"]].round(5)
    # weekday daily coin returns
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x["coin"] = coin
            dd.append(x)
    D = pd.concat(dd, ignore_index=True).dropna(subset=["coin_return"])
    D["wd"] = pd.to_datetime(D["day"]).dt.weekday
    D["u"] = D["coin_return"] - D.groupby("coin")["coin_return"].transform("mean")
    wdx = D.groupby("wd")[["u", "book_return"]].agg(["mean", "count"])
    out["weekday_coin_and_book"] = wdx.round(5)
    # book by coin
    out["book_by_coin"] = D.groupby("coin")["book_return"].agg(["mean", "count"]).round(6)
    return out
