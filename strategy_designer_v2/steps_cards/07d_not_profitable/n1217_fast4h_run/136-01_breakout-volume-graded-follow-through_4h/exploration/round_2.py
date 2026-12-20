def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    h = 3
    rows = []
    base = []
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].values
            prevmax = b["high"].shift(1).rolling(6, min_periods=6).max()
            brk = (b["close"] > prevmax).values
            vol = b["volume"]
            vr = np.log(vol / vol.shift(1).rolling(30, min_periods=30).mean()).values
            n = len(b)
            for i in range(0, n - h, h):
                r = c[i + h] / c[i] - 1
                allr.append(r)
                base.append({"coin": coin, "trend": b["regime_trend"].iloc[i], "agit": b["regime_agitation"].iloc[i],
                             "brk": bool(brk[i]), "vr": vr[i], "r": r, "w": w})
        drift[coin] = np.mean(allr)
    B = pd.DataFrame(base)
    B["ex"] = B["r"] - B["coin"].map(drift)
    B["vq"] = pd.cut(B["vr"], [-9, -0.3, 0.2, 0.5, 0.9, 9], labels=["light", "mid", "upper", "heavy", "vheavy"])
    # condition alone (no breakout) vs both, by trend and volume
    g = B.groupby(["trend", "brk", "vq"], observed=True)["ex"].agg(["mean", "count", "std"])
    g["t"] = g["mean"] / g["std"] * np.sqrt(g["count"])
    g["mean"] *= 100
    out["ex3_by_trend_brk_vol_%"] = g[["mean", "count", "t"]]
    # heavy breakouts long by window: net of cost 0.31%
    H = B[B.brk & (B.vr > 0.5)].copy()
    H["net"] = H["r"] - 0.0031
    gw = H.groupby("w")["net"].agg(["mean", "count"])
    gw["mean"] *= 100
    out["heavy_brk_long_net3_by_window_%"] = gw
    Hr = H[H.trend == "rising"]
    out["heavy_brk_long_net_rising_vs_not_%"] = pd.DataFrame({
        "rising_mean": [Hr["net"].mean() * 100], "rising_n": [len(Hr)],
        "rising_t": [stats.ttest_1samp(Hr["net"], 0).statistic],
        "other_mean": [H[H.trend != "rising"]["net"].mean() * 100], "other_n": [(H.trend != "rising").sum()]})
    # book falls: equal-weight daily book, chained in window order
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(w=w, coin=coin))
    D = pd.concat(dd)
    D["wn"] = D["w"].str[1:].astype(int)
    day = D.groupby(["wn", "day"])[["book_return", "coin_return"]].mean().dropna().reset_index()
    eq = (1 + day["book_return"]).cumprod()
    ddn = eq / eq.cummax() - 1
    day["dd"] = ddn.values
    day["in_fall"] = day["dd"] < -0.05
    out["deepest_fall_%"] = ddn.min() * 100
    out["days_in_fall_gt5pct_by_window"] = day.groupby("wn")["in_fall"].mean()
    # in falls: long vs short side gains
    side = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            a = b["postRebalance_current_allocation"].values[:-1]
            r = b["close"].pct_change().shift(-1).values[:-1]
            side.append(pd.DataFrame({"wn": int(w[1:]), "day": pd.to_datetime(b["timestamp"].values[:-1]).strftime("%Y-%m-%d"),
                                      "g": a * r, "side": np.sign(a), "trend": b["regime_trend"].values[:-1]}))
    S = pd.concat(side)
    S = S.merge(day[["wn", "day", "in_fall"]].assign(day=lambda x: pd.to_datetime(x["day"]).dt.strftime("%Y-%m-%d")), on=["wn", "day"], how="left")
    out["gain_sum_by_fall_side_trend"] = S[S.side != 0].groupby(["in_fall", "side", "trend"])["g"].agg(["sum", "count"])
    return out
