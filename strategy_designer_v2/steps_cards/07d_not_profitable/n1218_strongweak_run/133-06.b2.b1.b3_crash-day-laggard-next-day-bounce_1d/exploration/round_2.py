def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            lc = np.log(b["close"].astype(float))
            own = lc.diff()
            oth = [np.log(b[f"other_close_{k}"].astype(float)).diff() for k in range(1, 12) if f"other_close_{k}" in b]
            mkt = pd.concat([own] + oth, axis=1).mean(axis=1)
            sd60 = mkt.rolling(60, min_periods=20).std()
            c = b["close"].astype(float)
            d = pd.DataFrame({
                "coin": coin, "wn": int(w[1:]), "ts": pd.to_datetime(b["timestamp"]), "fc": b["forecast"],
                "alloc": b["postRebalance_current_allocation"].fillna(0), "prev": b["previous_allocation"].fillna(0),
                "z": mkt / sd60, "lag": own - mkt, "mkt5": mkt.rolling(5).sum(),
                "own20": lc.diff(20), "mkt20": mkt.rolling(20).sum(),
                "n1": c.shift(-1) / c - 1, "n2": c.shift(-2) / c - 1, "n3": c.shift(-3) / c - 1,
                "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D["day"] = D["ts"].dt.floor("D")
    for h in ["n1", "n2", "n3"]:
        D["ex_" + h] = D[h] - D["coin"].map(D.groupby("coin")["n1"].mean()) * int(h[1])
    out = {}

    def ct(g, col):
        g = g.dropna(subset=[col])
        m = g[col].mean(); cs = (g[col] - m).groupby(g["day"]).sum(); G = len(cs)
        se = np.sqrt((cs**2).sum() * G / max(G - 1, 1)) / len(g)
        return m, m / se if se > 0 else np.nan, len(g), G

    # horizons for deep cases
    r = []
    for lab, g in [("fc>=15", D[D.fc >= 15]), ("10<=fc<15", D[(D.fc >= 10) & (D.fc < 15)]), ("0<fc<10", D[(D.fc > 0) & (D.fc < 10)])]:
        for h in ["n1", "n2", "n3"]:
            m, t, n, G = ct(g, "ex_" + h)
            r.append({"grp": lab, "h": h, "mean_ex%": 100 * m, "t": t, "n": n, "days": G})
    out["horizons"] = pd.DataFrame(r)

    # simulated books: gain = alloc*n1 - cost*|alloc-prev|, by filter
    cost = 0.0034
    def book(mask, name):
        a = D["alloc"].where(mask, 0.0)
        p = a.groupby([D.coin, D.wn]).shift(1).fillna(0)
        g = a * D["n1"] - cost * (a - p).abs()
        hold = D["n1"]
        X = pd.DataFrame({"wn": D.wn, "day": D.day, "g": g, "h": hold}).dropna()
        dd_ = X.groupby(["wn", "day"])[["g", "h"]].mean().sort_index()
        v = (1 + dd_["g"]).cumprod(); mdd = (v / v.cummax() - 1).min()
        yr = v.iloc[-1] ** (365 / len(v)) - 1
        sh = dd_["g"].mean() / dd_["g"].std() * np.sqrt(365)
        shh = dd_["h"].mean() / dd_["h"].std() * np.sqrt(365)
        return {"book": name, "sharpe": sh, "minus_hold": sh - shh, "yearly%": 100 * yr, "mdd%": 100 * mdd,
                "calmar": yr / -mdd, "pos_share": (a.abs() > 1e-6).mean()}
    bb = [book(D.fc > 0, "all"), book(D.fc >= 10, "fc>=10"), book(D.fc >= 15, "fc>=15"),
          book((D.fc >= 10) & ~((D.trend == "rising") & (D.agit == "calm")), "fc>=10 not rising calm"),
          book((D.fc > 0) & (D.z < -1), "z<-1"), book((D.fc > 0) & (D.agit == "agitated"), "agitated"),
          book((D.fc >= 10) & (D.agit != "calm"), "fc>=10 not calm")]
    out["sim_books"] = pd.DataFrame(bb)

    # where book loses: alloc*n1 by fc bucket, per window of deep falls
    D["gain"] = D["alloc"] * D["n1"]
    pos = D[D.alloc.abs() > 1e-6]
    out["gain_by_fcbucket_bps"] = pos.groupby(pd.cut(pos.fc, [-1, 0, 3, 10, 15, 21]))["gain"].agg(
        mean_bps=lambda x: 1e4 * x.mean(), sum="sum", n="size")
    fallw = pos[pos.wn.isin([2, 3, 4, 12, 13])]
    out["fallwindows_gain_by_fc"] = fallw.groupby([fallw.wn, pd.cut(fallw.fc, [-1, 0, 10, 21])])["gain"].agg(["sum", "size"])
    # held when fc=0 (holding from min hold)?
    out["share_pos_with_fc0"] = float((pos.fc <= 0).mean())
    # agitation: calm vs agitated for deep cases, and condition alone (sharp fall, z<-1, laggard) in calm/agitated w/o signal
    deep = D[D.fc >= 10]
    out["deep_by_agit"] = deep.groupby("agit").apply(lambda g: pd.Series(dict(zip(["mean%", "t", "n", "days"], ct(g, "ex_n1")))))
    nosig = D[(D.fc <= 0)]
    out["nosignal_by_agit"] = nosig.groupby("agit").apply(lambda g: pd.Series(dict(zip(["mean%", "t", "n", "days"], ct(g, "ex_n1")))))
    # mkt5 context for deep cases: preceding 5-day market move
    deep = deep.assign(prior5=pd.qcut(deep["mkt5"] - deep["z"] * 0, 3, labels=False))
    out["deep_by_mkt5_tercile"] = deep.groupby("prior5").apply(lambda g: pd.Series(dict(zip(["mean%", "t", "n", "days"], ct(g, "ex_n1")))))
    return out
