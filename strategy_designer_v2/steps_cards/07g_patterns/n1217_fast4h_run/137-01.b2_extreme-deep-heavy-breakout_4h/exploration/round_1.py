def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]; v = b["volume"]
            rng = (h - l)
            mr = rng.rolling(30).mean().shift(1)
            mv = v.rolling(30).mean().shift(1)
            prevhigh = h.rolling(6).max().shift(1)
            prevlow = l.rolling(6).min().shift(1)
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "hour": pd.to_datetime(b["timestamp"]).dt.hour,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "raw": b.get("debug_info.components.deep_heavy_break.last_history_value"),
                "fc": b["forecast"],
                "clear": (c - prevhigh) / mr,
                "dropbelow": (prevlow - c) / mr,
                "barret_r": (c - o) / mr,
                "vratio": v / mv,
                "clv": (c - l) / rng.replace(0, np.nan),
                "volat": mr / c,
                "fwd3": c.shift(-3) / c - 1,
                "fwd6": c.shift(-6) / c - 1,
            })
            df["g3"] = (np.arange(len(df)) % 3 == 0)
            df["g6"] = (np.arange(len(df)) % 6 == 0)
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    g3 = A[A.g3].dropna(subset=["fwd3"]).copy()
    g3["ex"] = g3["fwd3"] - g3.groupby("coin")["fwd3"].transform("mean")
    g6 = A[A.g6].dropna(subset=["fwd6"]).copy()
    g6["ex"] = g6["fwd6"] - g6.groupby("coin")["fwd6"].transform("mean")

    def summ(df, key, col="ex"):
        gg = df.groupby(key)[col]
        r = pd.DataFrame({"n": gg.size(), "mean_bps": gg.mean() * 1e4,
                          "t": gg.mean() / (gg.std() / np.sqrt(gg.size()))})
        return r.round(2)

    out = {}
    # breakouts by clearance x volume
    bo = g3[g3["clear"] > 0].copy()
    bo["cq"] = pd.qcut(bo["clear"], 3, labels=["cL", "cM", "cH"])
    bo["vq"] = pd.qcut(bo["vratio"], 3, labels=["vL", "vM", "vH"])
    out["breakout clear x vol (3-bar ex)"] = summ(bo, ["cq", "vq"])
    bo["reg"] = bo["trend"].astype(str) + "_" + bo["agit"].astype(str)
    out["breakout by regime (3-bar ex)"] = summ(bo, "reg")
    out["breakout high-clear by regime"] = summ(bo[bo.cq == "cH"], "reg")
    # breakdowns below prior 24h low
    bd = g3[g3["dropbelow"] > 0].copy()
    bd["dq"] = pd.qcut(bd["dropbelow"], 4, labels=["d1", "d2", "d3", "d4"])
    out["breakdown depth quartile (3-bar ex)"] = summ(bd, "dq")
    bd["reg"] = bd["trend"].astype(str) + "_" + bd["agit"].astype(str)
    out["breakdown by regime"] = summ(bd, "reg")
    # all bars: bar return in ranges deciles
    g3["brq"] = pd.qcut(g3["barret_r"], 10, labels=False, duplicates="drop")
    out["bar return decile all (3-bar ex)"] = summ(g3, "brq")
    g6["brq"] = pd.qcut(g6["barret_r"], 10, labels=False, duplicates="drop")
    out["bar return decile all (6-bar ex)"] = summ(g6, "brq")
    out["hour (3-bar ex)"] = summ(g3, "hour")
    out["weekday (6-bar ex)"] = summ(g6, "wd")
    g3["volq"] = g3.groupby("coin")["volat"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    out["volatility tercile (3-bar ex)"] = summ(g3, "volq")
    g3["reg"] = g3["trend"].astype(str) + "_" + g3["agit"].astype(str)
    out["regime all bars (3-bar raw fwd)"] = summ(g3, "reg", "fwd3")
    # book by regime: days
    drows = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            b = data["bars"][coin][w].copy()
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            last = b.groupby("day")[["regime_trend", "regime_agitation"]].last().shift(1)
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"])
            dd = dd.merge(last, left_on="day", right_index=True, how="left")
            drows.append(dd)
    D = pd.concat(drows, ignore_index=True)
    D["reg"] = D["regime_trend"].astype(str) + "_" + D["regime_agitation"].astype(str)
    D["diff"] = D["book_return"] - D["coin_return"]
    gg = D.groupby("reg")
    out["book by regime (coin-days)"] = pd.DataFrame({
        "n": gg.size(), "book_bps": gg["book_return"].mean() * 1e4,
        "coin_bps": gg["coin_return"].mean() * 1e4,
        "book_t": gg["book_return"].mean() / (gg["book_return"].std() / np.sqrt(gg.size()))}).round(2)
    return out
