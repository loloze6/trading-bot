def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    H = [5, 10, 20]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            n = len(c)
            f = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(n)})
            f["ca"] = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values
            f["r5"] = c / c.shift(5) - 1
            f["r20"] = c / c.shift(20) - 1
            f["r1"] = c / c.shift(1) - 1
            f["depth60"] = c / c.rolling(60, min_periods=30).max() - 1
            f["vol20"] = f["r1"].rolling(20).std()
            f["volr"] = b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean()
            rng = (b["high"] - b["low"]).astype(float)
            f["clpos"] = ((b["close"] - b["low"]) / rng.replace(0, np.nan)).values
            f["rng_rel"] = (rng / c) / (rng / c).rolling(20).mean()
            f["ma20dist"] = c / c.rolling(20).mean() - 1
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday.values
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            for h in H:
                f[f"fwd{h}"] = c.shift(-h) / c - 1
                f[f"grid{h}"] = (np.arange(n) % h == 0)
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # holding drift per coin per horizon on grid
    for h in H:
        g = A[A[f"grid{h}"] & A[f"fwd{h}"].notna()]
        drift = g.groupby("coin")[f"fwd{h}"].mean()
        A[f"ex{h}"] = A[f"fwd{h}"] - A["coin"].map(drift)
    ca = A[A["ca"]]
    out["ca share of bars"] = float(A["ca"].mean())
    # base: excess in regime per horizon
    base = []
    for h in H:
        g = ca[ca[f"grid{h}"] & ca[f"ex{h}"].notna()]
        d = g.groupby("day")[f"ex{h}"].sum()
        base.append({"h": h, "cases": len(g), "days": len(d), "mean_ex": g[f"ex{h}"].mean(),
                     "t_day": d.mean() / (d.std(ddof=1) / np.sqrt(len(d))) * len(d) / len(g) * len(g) / len(d) if len(d) > 2 else np.nan})
    out["regime excess by horizon"] = pd.DataFrame(base)
    # signal quintile tables and day-clustered slopes
    sigs = ["r5", "r20", "depth60", "vol20", "volr", "clpos", "rng_rel", "ma20dist", "r1"]
    slope_rows = []
    for h in H:
        g = ca[ca[f"grid{h}"] & ca[f"ex{h}"].notna()]
        for s in sigs:
            gg = g[[s, f"ex{h}", "day"]].dropna()
            if len(gg) < 20: continue
            x = (gg[s] - gg[s].mean()) / gg[s].std()
            y = gg[f"ex{h}"]
            beta = np.sum(x * (y - y.mean())) / np.sum(x * x)
            resid = y - y.mean() - beta * x
            sc = (x * resid).groupby(gg["day"].values).sum()
            G = len(sc)
            se = np.sqrt(G / (G - 1) * np.sum(sc ** 2)) / np.sum(x * x)
            rho = stats.spearmanr(gg[s], y).correlation
            slope_rows.append({"h": h, "sig": s, "n": len(gg), "days": G, "beta_per_sd": beta, "t": beta / se, "spear": rho})
    out["slopes in regime"] = pd.DataFrame(slope_rows)
    # quintiles for r20, h=20 and h=10
    for h in [10, 20]:
        g = ca[ca[f"grid{h}"] & ca[f"ex{h}"].notna()].copy()
        for s in ["r20", "volr", "ma20dist"]:
            gg = g[[s, f"ex{h}"]].dropna().copy()
            gg["q"] = pd.qcut(gg[s], 4, labels=False, duplicates="drop")
            out[f"q4 {s} h{h}"] = gg.groupby("q").agg(n=(f"ex{h}", "size"), sig_mean=(s, "mean"), ex_mean=(f"ex{h}", "mean"), hit_neg=(f"ex{h}", lambda v: (v < 0).mean()))
    # weekday on 1-day returns in regime
    g1 = ca[["wd", "r1"]].copy()
    g1["next1"] = ca["fwd5"] * 0  # placeholder
    nx = A.groupby(["coin", "win"])["r1"].shift(-1)
    ca2 = A.assign(n1=nx)[A["ca"]]
    out["weekday next-day ret in regime"] = ca2.groupby("wd")["n1"].agg(["count", "mean"])
    # book
    dd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            dd.append(d.assign(coin=coin, win=w))
    D = pd.concat(dd)
    out["book daily mean by window"] = D.groupby("win")["book_return"].agg(["count", "mean"]).T if False else D.groupby("win")["book_return"].agg(["count", "mean", "sum"])
    return out
