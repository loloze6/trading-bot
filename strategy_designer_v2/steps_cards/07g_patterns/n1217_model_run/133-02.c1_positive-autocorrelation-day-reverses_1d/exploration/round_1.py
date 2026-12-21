def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r = c.pct_change()
            df = pd.DataFrame({
                "coin": coin, "win": w, "ts": pd.to_datetime(b["timestamp"]),
                "r": r, "nxt": c.shift(-1) / c - 1,
                "n3": c.shift(-3) / c - 1,
                "pos": b["postRebalance_current_allocation"].astype(float),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "slot": b["regime"], "vol": b["volume"].astype(float),
                "pos_in_win": np.arange(len(b)),
            })
            sd = r.rolling(60, min_periods=30).std()
            df["z"] = r / sd
            df["ac"] = r.rolling(60, min_periods=30).corr(r.shift(1))
            df["volz"] = np.log(df["vol"] / df["vol"].rolling(30, min_periods=15).mean())
            df["rng"] = (b["high"] - b["low"]).astype(float) / c / sd
            df["clv"] = ((c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan)).astype(float)
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    cm = d.groupby("coin")["nxt"].mean()
    d["ex"] = d["nxt"] - d["coin"].map(cm)
    d["day"] = d["ts"].dt.floor("D")
    d = d.dropna(subset=["ex", "z"])

    def tday(v, day):
        s = pd.Series(v.values, index=day.values).groupby(level=0).sum()
        n = len(v)
        return pd.Series({"mean_bps": v.mean() * 1e4, "t": s.mean() / (s.std() / np.sqrt(len(s))), "n": n, "days": len(s)})

    out = {}
    d["cont"] = np.sign(d["r"]) * d["ex"]
    d["acb"] = pd.cut(d["ac"], [-1, -0.1, 0, 0.1, 1])
    out["continuation by AC bucket"] = d.groupby("acb", observed=True).apply(lambda g: tday(g["cont"], g["day"]))
    d["zb"] = pd.cut(d["z"], [-99, -2, -1, -0.3, 0.3, 1, 2, 99])
    out["next excess by z bucket"] = d.groupby("zb", observed=True).apply(lambda g: tday(g["ex"], g["day"]))
    d["reg"] = d["trend"].astype(str) + "_" + d["agit"].astype(str)
    out["continuation by regime"] = d.groupby("reg").apply(lambda g: tday(g["cont"], g["day"]))
    out["next excess by regime"] = d.groupby("reg").apply(lambda g: tday(g["ex"], g["day"]))
    d["wd"] = (d["ts"] + pd.Timedelta(days=1)).dt.dayofweek
    out["next excess by next weekday"] = d.groupby("wd").apply(lambda g: tday(g["ex"], g["day"]))
    d["vb"] = pd.qcut(d["volz"], 5, duplicates="drop")
    out["continuation by volume surprise quintile"] = d.groupby("vb", observed=True).apply(lambda g: tday(g["cont"], g["day"]))
    d["cb"] = pd.cut(d["clv"], [0, 0.2, 0.4, 0.6, 0.8, 1.0], include_lowest=True)
    out["next excess by close location"] = d.groupby("cb", observed=True).apply(lambda g: tday(g["ex"], g["day"]))
    g3 = d[(d["pos_in_win"] % 3 == 0)].dropna(subset=["n3"])
    g3 = g3.assign(ex3=g3["n3"] - g3["coin"].map(d.groupby("coin")["nxt"].mean()) * 3)
    out["3d excess by z bucket (grid 3)"] = g3.groupby("zb", observed=True).apply(lambda g: tday(g["ex3"], g["day"]))
    d["book"] = d["pos"] * d["nxt"]
    out["book gain by regime"] = d.groupby("reg").apply(lambda g: tday(g["book"], g["day"]))
    return out
