def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float); o = b["open"].astype(float)
            v = b["volume"].astype(float)
            d = pd.DataFrame()
            d["coin"] = coin; d["win"] = w
            d["nxt"] = c.shift(-1) / c - 1
            d["r1"] = c / c.shift(1) - 1
            d["r3"] = c / c.shift(3) - 1
            d["r7"] = c / c.shift(7) - 1
            d["r20"] = c / c.shift(20) - 1
            rng = (h - l)
            d["cl"] = (c - l) / rng.replace(0, np.nan)
            d["relr"] = rng / c
            d["rexp"] = d["relr"] / d["relr"].rolling(20, min_periods=20).mean() - 1
            d["dhigh"] = (h - c) / c
            d["body"] = (c - o) / c
            d["vexp"] = v / v.rolling(20, min_periods=20).mean() - 1
            d["vol20"] = d["r1"].rolling(20, min_periods=15).std()
            d["dd20"] = c / c.rolling(20, min_periods=20).max() - 1
            d["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            d["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            d["fc"] = b["forecast"].astype(float)
            d["pos"] = b["postRebalance_current_allocation"].astype(float)
            d["reg"] = b["regime_trend"].astype(str) + " " + b["regime_agitation"].astype(str)
            d["coin"] = coin; d["win"] = w
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    mu = D.groupby("coin")["nxt"].mean()
    D["ex"] = D["nxt"] - D["coin"].map(mu)
    CA = D[D["reg"] == "choppy agitated"].dropna(subset=["ex"])
    out = {}
    out["regime counts"] = D.groupby("reg")["ex"].agg(["count", "mean"])
    def tab(col, q=5):
        x = CA.dropna(subset=[col])
        g = pd.qcut(x[col], q, duplicates="drop")
        t = x.groupby(g, observed=True)["ex"].agg(["count", "mean", "std"])
        t["t"] = t["mean"] / (t["std"] / np.sqrt(t["count"]))
        t.index = [f"q{i+1}" for i in range(len(t))]
        t["lo"] = x.groupby(g, observed=True)[col].min().values
        return t
    for col in ["cl", "rexp", "dhigh", "r1", "r3", "r7", "r20", "body", "vexp", "dd20", "vol20"]:
        out["CA by " + col] = tab(col)
    t = CA.groupby("wd")["ex"].agg(["count", "mean", "std"]); t["t"] = t["mean"]/(t["std"]/np.sqrt(t["count"]))
    out["CA by weekday"] = t
    t = CA.groupby("yr")["ex"].agg(["count", "mean"]); out["CA by year"] = t
    # interactions: low close & r7
    x = CA.dropna(subset=["cl", "r7"])
    x = x.assign(lowc=(x["cl"] < 0.5), r7q=pd.qcut(x["r7"], 3, labels=["r7lo", "r7mid", "r7hi"]))
    out["CA lowclose x r7"] = x.groupby(["lowc", "r7q"], observed=True)["ex"].agg(["count", "mean"])
    # in-position vs not in CA
    out["CA held vs not"] = CA.groupby(CA["pos"] > 0)["ex"].agg(["count", "mean"])
    return out
