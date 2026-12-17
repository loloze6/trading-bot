def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r = c.pct_change()
            sd = r.rolling(20).std()
            vr = v / v.rolling(20).mean()
            fwd2 = c.shift(-2) / c - 1
            fwd5 = c.shift(-5) / c - 1
            r5 = c / c.shift(5) - 1
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "ret": r, "z": r / sd, "vr": vr, "f2": fwd2, "f5": fwd5,
                               "r5z": r5 / (sd * np.sqrt(5)),
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                               "fc": b["forecast"], "alloc": b["postRebalance_current_allocation"],
                               "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    g2 = A[A["pos"] % 2 == 0].copy()
    m2 = g2.groupby("coin")["f2"].mean()
    g2["ex2"] = g2["f2"] - g2["coin"].map(m2)
    g5 = A[A["pos"] % 5 == 0].copy()
    m5 = g5.groupby("coin")["f5"].mean()
    g5["ex5"] = g5["f5"] - g5["coin"].map(m5)

    def tday(d, col):
        d = d.dropna(subset=[col])
        s = d.groupby("day")[col].sum()
        n = len(d)
        if len(s) < 5: return (n, np.nan, np.nan)
        mean = d[col].mean()
        dev = (d[col] - mean).groupby(d["day"]).sum()
        se = np.sqrt((dev**2).sum()) / n
        return (n, mean, mean / se if se > 0 else np.nan)

    out = {}
    # 1. choppy down days: fall z buckets x volume buckets
    ch = g2[(g2["trend"] == "choppy") & (g2["ret"] < 0)].dropna(subset=["z", "vr", "ex2"]).copy()
    ch["zb"] = pd.qcut(-ch["z"], 3, labels=["small", "mid", "large"])
    ch["vb"] = pd.qcut(ch["vr"], 3, labels=["quiet", "normal", "heavy"])
    res = []
    for (zb, vb), d in ch.groupby(["zb", "vb"]):
        n, m, t = tday(d, "ex2"); res.append({"fall": zb, "vol": vb, "n": n, "mean_ex2_pct": m*100, "t": t})
    out["choppy down: fall x volume (ex 2d)"] = pd.DataFrame(res)
    # 2. by regime trend x agitation, all down days graded by fall, and up days
    res = []
    for (tr, ag), d in g2.dropna(subset=["z", "ex2"]).groupby(["trend", "agit"]):
        for side, dd in [("down", d[d["ret"] < 0]), ("up", d[d["ret"] > 0])]:
            for lab, q in [("big", dd[dd["z"].abs() > 1.0]), ("small", dd[dd["z"].abs() <= 1.0])]:
                n, m, t = tday(q, "ex2")
                res.append({"trend": tr, "agit": ag, "day": side, "size": lab, "n": n, "mean_ex2_pct": m*100 if m == m else np.nan, "t": t})
    out["ex2 by regime, day side, size"] = pd.DataFrame(res)
    # 3. 5-day horizon after 5-day moves in choppy, by agitation
    res = []
    d5 = g5[g5["trend"] == "choppy"].dropna(subset=["r5z", "ex5"]).copy()
    d5["b"] = pd.qcut(d5["r5z"], 5, labels=False)
    for (ag, b), d in d5.groupby(["agit", "b"]):
        n, m, t = tday(d, "ex5"); res.append({"agit": ag, "r5z_quint": b, "n": n, "mean_ex5_pct": m*100, "t": t})
    out["choppy: 5d move quintile -> next 5d"] = pd.DataFrame(res)
    # 4. book by agitation & weekday
    days = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w]
            reg = pd.DataFrame({"day": pd.to_datetime(bb["timestamp"]).dt.floor("D"),
                                "tr": bb["regime_trend"], "ag": bb["regime_agitation"]}).groupby("day").last()
            dd = d.copy(); dd["day"] = pd.to_datetime(dd["day"]).dt.floor("D")
            dd = dd.merge(reg, left_on="day", right_index=True, how="left")
            dd["tr_prev"] = dd["tr"].shift(1); dd["ag_prev"] = dd["ag"].shift(1)
            dd["coin"] = coin
            days.append(dd)
    D = pd.concat(days, ignore_index=True)
    Dc = D[D["tr_prev"] == "choppy"]
    out["book in choppy by agitation"] = Dc.groupby("ag_prev")["book_return"].agg(["count", "mean", "std"]).assign(t=lambda x: x["mean"]/(x["std"]/np.sqrt(x["count"])))
    out["book in choppy by year"] = Dc.groupby(Dc["day"].dt.year)["book_return"].agg(["count", "mean"])
    # 5. regression coefficients within choppy down days
    X = ch[["z", "vr"]].copy(); X["f"] = -X["z"]; X["p"] = X["f"] * X["vr"]
    import numpy.linalg as la
    M = np.column_stack([np.ones(len(X)), X["f"], X["vr"], X["p"]]); y = ch["ex2"].values
    beta = la.lstsq(M, y, rcond=None)[0]
    out["reg coefs const,fall,vol,prod"] = pd.Series(beta)
    return out
