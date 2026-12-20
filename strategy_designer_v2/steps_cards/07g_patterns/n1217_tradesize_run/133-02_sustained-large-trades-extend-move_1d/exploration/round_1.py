def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 40: continue
            c = b["close"].astype(float)
            size = b["volume"].astype(float) / b["trade_count"].replace(0, np.nan).astype(float)
            ts = size / size.rolling(30).mean()
            tc = b["trade_count"].astype(float) / b["trade_count"].astype(float).rolling(30).mean()
            vr = b["volume"].astype(float) / b["volume"].astype(float).rolling(30).mean()
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            r3 = c / c.shift(3) - 1
            run = (ts > 1).astype(int)
            g = (run != run.shift()).cumsum()
            runlen = run.groupby(g).cumsum()
            fwd5 = c.shift(-5) / c - 1
            fwd1 = c.shift(-1) / c - 1
            idx = np.arange(0, len(b), 5)
            d = pd.DataFrame({
                "coin": coin, "w": w, "ts": ts, "tc": tc, "vr": vr, "r3": r3,
                "r3z": r3 / (vol20 * np.sqrt(3)), "r1z": r1 / vol20, "runlen": runlen,
                "fwd5": fwd5, "vol20": vol20, "fc": b["forecast"],
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday}).iloc[idx]
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift = D.groupby("coin")["fwd5"].mean()
    sdc = D.groupby("coin")["fwd5"].std()
    D["ex"] = D["fwd5"] - D["coin"].map(drift)
    D["sig"] = np.sign(D["r3"]) * D["ex"]
    D = D.dropna(subset=["ex", "ts", "tc", "r3z"])

    def tstat(x, days):
        x = pd.Series(x.values); dd = pd.Series(days.values)
        m = x.mean(); S = (x - m).groupby(dd).sum()
        se = np.sqrt((S ** 2).sum()) / len(x)
        return m / se if se > 0 else np.nan

    def tab(col, val, by):
        out = []
        for k, gg in D.groupby(by, observed=True):
            out.append({"grp": str(k), "n": len(gg), "mean%": 100 * gg[val].mean(),
                        "t": tstat(gg[val], gg["day"])})
        return pd.DataFrame(out)

    D["tsq"] = pd.qcut(D["ts"], 5, labels=False)
    D["tcq"] = pd.qcut(D["tc"], 5, labels=False)
    D["vrq"] = pd.qcut(D["vr"], 5, labels=False)
    D["r3q"] = pd.qcut(D["r3z"], 5, labels=False)
    D["volq"] = D.groupby("coin")["vol20"].transform(lambda s: pd.qcut(s, 3, labels=False, duplicates="drop"))
    D["reg"] = D["trend"].astype(str) + " " + D["agit"].astype(str)
    D["crowd"] = np.where((D["tc"] > 1) & (D["ts"] < 1), "tc up ts down",
                  np.where((D["ts"] > 1) & (D["tc"] < 1), "ts up tc down", "other"))
    res = {
        "n cases": len(D),
        "signed cont by ts quintile": tab("tsq", "sig", "tsq"),
        "signed cont by tc quintile": tab("tcq", "sig", "tcq"),
        "signed cont by vol-ratio quintile": tab("vrq", "sig", "vrq"),
        "signed cont by crowd": tab("crowd", "sig", "crowd"),
        "excess by r3z quintile (unsigned)": tab("r3q", "ex", "r3q"),
        "signed cont by regime": tab("reg", "sig", "reg"),
        "excess by regime": tab("reg", "ex", "reg"),
        "excess by volq": tab("volq", "ex", "volq"),
        "excess by weekday": tab("wd", "ex", "wd"),
        "signed cont by runlen>=3": tab("x", "sig", D["runlen"].clip(upper=6)),
    }
    # book by regime: daily
    br = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            bb = b.copy(); bb["day"] = pd.to_datetime(bb["timestamp"]).dt.floor("D")
            last = bb.groupby("day").last()
            dd = data["days"][coin][w].set_index("day")
            br.append(pd.DataFrame({"r": dd["book_return"].values,
                       "reg": (last["regime_trend"].astype(str) + " " + last["regime_agitation"].astype(str)).shift(1).values}))
    B = pd.concat(br).dropna()
    res["book daily by prior regime"] = B.groupby("reg")["r"].agg(["count", "mean", "std"]).assign(
        t=lambda x: x["mean"] / x["std"] * np.sqrt(x["count"]), mean_bps=lambda x: x["mean"] * 1e4)
    return res
