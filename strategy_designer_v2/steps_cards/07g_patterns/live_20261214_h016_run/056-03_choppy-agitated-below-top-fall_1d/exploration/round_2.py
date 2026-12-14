def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, wins in bars.items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            n = len(c)
            f = pd.DataFrame({"coin": coin, "win": w})
            f["ca"] = ((b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")).values
            f["r1"] = c / c.shift(1) - 1
            f["r3"] = c / c.shift(3) - 1
            f["r20"] = c / c.shift(20) - 1
            f["vol20"] = f["r1"].rolling(20).std()
            f["z1"] = f["r1"] / f["vol20"].shift(1)
            f["volr"] = b["volume"].astype(float) / b["volume"].astype(float).rolling(20).mean()
            rng = (b["high"] - b["low"]).astype(float)
            f["clpos"] = ((b["close"] - b["low"]) / rng.replace(0, np.nan)).values
            f["rng_rel"] = (rng / c) / (rng / c).rolling(20).mean()
            f["up_vol"] = f["volr"] * np.sign(f["r1"])
            f["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D").values
            f["year"] = pd.to_datetime(b["timestamp"]).dt.year.values
            for h in [1, 3, 5]:
                f[f"fwd{h}"] = c.shift(-h) / c - 1
                f[f"grid{h}"] = (np.arange(n) % h == 0)
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    for h in [1, 3, 5]:
        g = A[A[f"grid{h}"] & A[f"fwd{h}"].notna()]
        drift = g.groupby("coin")[f"fwd{h}"].mean()
        sd = g.groupby("coin")[f"fwd{h}"].std()
        A[f"ex{h}"] = A[f"fwd{h}"] - A["coin"].map(drift)
        A[f"st{h}"] = A[f"ex{h}"] / A["coin"].map(sd)
    ca = A[A["ca"]]
    def ctt(v, day):
        d = v.groupby(day.values).sum()
        G = len(d)
        return v.mean(), v.mean() * len(v) / np.sqrt(G / (G - 1) * np.sum((d - d.mean() * 0) ** 2)) if G > 2 else np.nan, len(v), G
    base = []
    for h in [1, 3, 5]:
        g = ca[ca[f"grid{h}"] & ca[f"ex{h}"].notna()]
        m, t, n_, G = ctt(g[f"ex{h}"], g["day"])
        base.append({"h": h, "mean_ex": m, "t": t, "n": n_, "days": G})
    out["regime excess"] = pd.DataFrame(base)
    sigs = ["r1", "z1", "r3", "r20", "volr", "up_vol", "clpos", "rng_rel"]
    sl = []
    for h in [1, 3, 5]:
        g = ca[ca[f"grid{h}"]]
        for s in sigs:
            gg = g[[s, f"st{h}", "day"]].dropna()
            x = (gg[s] - gg[s].mean()) / gg[s].std()
            y = gg[f"st{h}"]
            beta = np.sum(x * (y - y.mean())) / np.sum(x * x)
            res = y - y.mean() - beta * x
            sc = (x * res).groupby(gg["day"].values).sum()
            G = len(sc)
            se = np.sqrt(G / (G - 1) * np.sum(sc ** 2)) / np.sum(x * x)
            sl.append({"h": h, "sig": s, "n": len(gg), "days": G, "beta_sd": beta, "t": beta / se})
    out["slopes std excess"] = pd.DataFrame(sl)
    g = ca[ca["grid3"]][["volr", "r1", "st3", "year"]].dropna().copy()
    g["q"] = pd.qcut(g["volr"], 4, labels=False)
    out["volr q4 h3"] = g.groupby("q").agg(n=("st3", "size"), volr=("volr", "mean"), st=("st3", "mean"))
    g["up"] = g["r1"] > 0
    out["volr x up h3"] = g.groupby(["up", "q"])["st3"].agg(["count", "mean"])
    out["regime excess by year h3"] = ca[ca["grid3"]].groupby("year")["st3"].agg(["count", "mean"])
    out["regime excess by coin h5"] = ca[ca["grid5"]].groupby("coin")["st5"].agg(["count", "mean"])
    return out
