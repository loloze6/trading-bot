def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            v = b["volume"].astype(float)
            r1 = c.pct_change()
            ts = pd.to_datetime(b["timestamp"])
            d = pd.DataFrame({
                "coin": coin, "win": w, "wn": int(w[1:]),
                "pos": np.arange(len(b)),
                "day": ts.dt.floor("D"),
                "fwd": c.shift(-H) / c - 1,
                "ret1": r1,
                "ret5": c / c.shift(5) - 1,
                "ret30": c / c.shift(30) - 1,
                "ret20": c / c.shift(20) - 1,
                "ret60": c / c.shift(60) - 1,
                "dist_high": c / c.rolling(30, min_periods=30).max() - 1,
                "vol30": r1.rolling(30, min_periods=20).std(),
                "relvol": v / v.rolling(30, min_periods=20).mean(),
                "wd": ts.dt.weekday,
            })
            d["ret5s"] = d["ret5"] / (d["vol30"] * np.sqrt(5))
            d["sgnvol"] = np.sign(d["ret1"]) * np.log(d["relvol"])
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    G = A[(A["pos"] % H == 0) & A["fwd"].notna()].copy()
    G["ex"] = G["fwd"] - G["coin"].map(G.groupby("coin")["fwd"].mean())
    G["half"] = np.where(G["wn"] <= 12, "early", "late")
    def dayt(s, days):
        x = pd.DataFrame({"v": s - s.mean(), "d": days}).groupby("d")["v"].sum()
        n = len(s); g = len(x)
        se = np.sqrt((x ** 2).sum() * g / (g - 1)) / n
        return s.mean() / se, g
    out = {}
    res = []
    for k in ["ret5s", "ret5", "ret20", "ret30", "dist_high", "sgnvol", "relvol"]:
        for sub, df in [("all", G), ("early", G[G.half == "early"]), ("late", G[G.half == "late"]),
                        ("choppy", G[G["ret60"].abs() <= 0.10]), ("falling", G[G["ret60"] < -0.10]),
                        ("rising", G[G["ret60"] > 0.10])]:
            x = df[[k, "ex", "day"]].dropna()
            if len(x) < 30: continue
            z = (x[k] - x[k].mean()) / x[k].std()
            prod = z * x["ex"]
            t, g = dayt(prod, x["day"])
            rho = stats.spearmanr(x[k], x["ex"])[0]
            res.append([k, sub, len(x), g, round(rho, 4), round(prod.mean(), 5), round(t, 2)])
    out["graded_slope"] = pd.DataFrame(res, columns=["var", "sub", "n", "days", "spearman", "slope_ex", "t_day"])
    # weekday stability
    wdr = []
    for h in ["early", "late"]:
        for wd in range(7):
            x = G[(G.half == h) & (G.wd == wd)]
            t, g = dayt(x["ex"], x["day"]) if len(x) > 10 else (np.nan, 0)
            wdr.append([h, wd, len(x), round(x["ex"].mean(), 4), round(t, 2)])
    out["weekday_by_half"] = pd.DataFrame(wdr, columns=["half", "wd", "n", "mean_ex", "t_day"])
    # ret5 quintiles by half
    q = []
    for h in ["early", "late"]:
        x = G[G.half == h][["ret5s", "ex", "day"]].dropna()
        x["b"] = pd.qcut(x["ret5s"].rank(method="first"), 5, labels=False)
        for bb, y in x.groupby("b"):
            t, g = dayt(y["ex"], y["day"])
            q.append([h, bb, len(y), round(y["ret5s"].mean(), 2), round(y["ex"].mean(), 4), round(t, 2)])
    out["ret5s_quint_by_half"] = pd.DataFrame(q, columns=["half", "q", "n", "ret5s", "mean_ex", "t_day"])
    # book: worst/best days context
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            x = d.copy(); x["coin"] = coin; x["win"] = w
            dd.append(x)
    D = pd.concat(dd).dropna(subset=["book_return"])
    B = D.groupby(["win", "day"]).agg(book=("book_return", "mean"), coin=("coin_return", "mean")).reset_index()
    B["dec"] = pd.qcut(B["book"].rank(method="first"), 10, labels=False)
    out["book_deciles"] = B.groupby("dec").agg(n=("book", "size"), book=("book", "mean"), mkt=("coin", "mean")).round(5)
    out["book_mkt_corr"] = round(B[["book", "coin"]].corr().iloc[0, 1], 3)
    out["book_mean_by_half"] = B.assign(h=np.where(B.win.str[1:].astype(int) <= 12, "early", "late")).groupby("h")["book"].agg(["size", "mean", "std"]).round(5)
    return out
