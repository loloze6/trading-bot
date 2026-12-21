def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 50:
                continue
            c = b["close"].astype(float); hi = b["high"].astype(float); lo = b["low"].astype(float)
            o = b["open"].astype(float); v = b["volume"].astype(float)
            prevhi = hi.shift(1).rolling(6).max()
            prevlo = lo.shift(1).rolling(6).min()
            rng = (hi - lo).shift(1).rolling(30).mean()
            vr = v / v.shift(1).rolling(30).mean()
            r1 = c.pct_change()
            r6b = c / c.shift(6) - 1
            vol30 = r1.shift(0).rolling(30).std()
            fwd = c.shift(-H) / c - 1
            fwd6 = c.shift(-6) / c - 1
            pos = np.arange(len(b))
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "grid": pos % H == 0, "grid6": pos % 6 == 0,
                "depth": (c - prevhi) / rng, "ddepth": (prevlo - c) / rng,
                "vr": vr, "r1": r1, "r1z": r1 / vol30, "r6b": r6b, "vol30": vol30,
                "fwd": fwd, "fwd6": fwd6,
                "clv": (c - lo) / (hi - lo).replace(0, np.nan),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
            })
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["day"] = A["ts"].dt.floor("D")
    A["hour"] = A["ts"].dt.hour
    G = A[A["grid"] & A["fwd"].notna()].copy()
    cm = G.groupby("coin")["fwd"].mean()
    G["ex"] = G["fwd"] - G["coin"].map(cm)
    G6 = A[A["grid6"] & A["fwd6"].notna()].copy()
    cm6 = G6.groupby("coin")["fwd6"].mean()
    G6["ex"] = G6["fwd6"] - G6["coin"].map(cm6)

    def summ(d, col="ex"):
        d = d[d[col].notna()]
        n = len(d)
        if n < 5:
            return pd.Series({"n": n, "mean%": np.nan, "t_day": np.nan, "days": 0})
        s = d.groupby("day")[col].sum()
        m = d[col].mean()
        dev = (d[col] - m).groupby(d["day"]).sum()
        se = np.sqrt((dev ** 2).sum()) / n
        return pd.Series({"n": n, "mean%": 100 * m, "t_day": m / se if se > 0 else np.nan, "days": len(s)})

    out = {}
    br = G[G["depth"] > 0].copy()
    br["dq"] = pd.qcut(br["depth"], 3, labels=["d_lo", "d_mid", "d_hi"])
    br["vq"] = pd.qcut(br["vr"], 3, labels=["v_lo", "v_mid", "v_hi"])
    out["breakout depth x volume (3bar ex)"] = br.groupby(["dq", "vq"]).apply(summ).round(3)
    out["all breakouts vs none"] = pd.DataFrame({"break": summ(br), "nobreak": summ(G[~(G["depth"] > 0)])}).T.round(3)
    out["breakouts by regime"] = br.groupby(["trend", "agit"]).apply(summ).round(3)
    out["breakouts by hour"] = br.groupby("hour").apply(summ).round(3)
    bd = G[G["ddepth"] > 0].copy()
    bd["dq"] = pd.qcut(bd["ddepth"], 3, labels=["d_lo", "d_mid", "d_hi"])
    out["breakdown below 24h low by depth (3bar ex)"] = bd.groupby("dq").apply(summ).round(3)
    out["breakdown by regime"] = bd.groupby(["trend", "agit"]).apply(summ).round(3)
    G["zq"] = pd.qcut(G["r1z"], 10, labels=False, duplicates="drop")
    out["all bars: 1-bar z decile -> 3bar ex"] = G.groupby("zq").apply(summ).round(3)
    G6["zq"] = pd.qcut(G6["r6b"] / (G6["vol30"] * np.sqrt(6)), 10, labels=False, duplicates="drop")
    out["all bars: 24h move z decile -> 6bar ex"] = G6.groupby("zq").apply(summ).round(3)
    out["all bars by regime (3bar ex)"] = G.groupby(["trend", "agit"]).apply(summ).round(3)
    out["all bars by hour"] = G.groupby("hour").apply(summ).round(3)
    G["wd"] = G["ts"].dt.dayofweek
    out["all bars by weekday"] = G.groupby("wd").apply(summ).round(3)
    G["volq"] = G.groupby("coin")["vol30"].transform(lambda x: pd.qcut(x, 5, labels=False, duplicates="drop"))
    out["all bars by vol quintile"] = G.groupby("volq").apply(summ).round(3)
    # book days
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; D.append(d)
    D = pd.concat(D, ignore_index=True)
    bd_ = D.groupby("day")[["book_return", "coin_return"]].mean().dropna()
    out["book vs hold daily (bps)"] = pd.Series({
        "book_mean": 1e4 * bd_["book_return"].mean(), "hold_mean": 1e4 * bd_["coin_return"].mean(),
        "corr": bd_.corr().iloc[0, 1], "n_days": len(bd_)}).round(3)
    return out
