def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]; v = b["volume"]
            rng = (h - l)
            mr = rng.rolling(30).mean().shift(1)
            mv = v.rolling(30).mean().shift(1)
            prevhigh = h.rolling(6).max().shift(1)
            prevlow = l.rolling(6).min().shift(1)
            ts = pd.to_datetime(b["timestamp"])
            df = pd.DataFrame({
                "coin": coin, "win": w, "year": ts.dt.year, "wd": ts.dt.weekday, "hour": ts.dt.hour,
                "trend": b["regime_trend"].astype(str), "agit": b["regime_agitation"].astype(str),
                "fc": b["forecast"],
                "clear": (c - prevhigh) / mr,
                "dropbelow": (prevlow - c) / mr,
                "vratio": v / mv,
                "fwd3": c.shift(-3) / c - 1, "fwd6": c.shift(-6) / c - 1, "fwd12": c.shift(-12) / c - 1,
            })
            df["pos"] = np.arange(len(df))
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A["reg"] = A["trend"] + "_" + A["agit"]
    out = {}
    def summ(df, key, col):
        gg = df.groupby(key)[col]
        return pd.DataFrame({"n": gg.size(), "mean_bps": gg.mean() * 1e4,
                             "t": gg.mean() / (gg.std() / np.sqrt(gg.size()))}).round(2)
    for hz in (3, 6, 12):
        G = A[(A.pos % hz == 0)].dropna(subset=[f"fwd{hz}"]).copy()
        G["ex"] = G[f"fwd{hz}"] - G.groupby("coin")[f"fwd{hz}"].transform("mean")
        bo = G[(G.clear > 0) & G.vratio.notna()].copy()
        bo["prod"] = bo.clear * bo.vratio
        bo["pq"] = pd.qcut(bo["prod"], 5, labels=False)
        out[f"breakout product quintile ex {hz}b"] = summ(bo, "pq", "ex")
        if hz == 3:
            top = bo[bo.pq == 4]
            out["top quintile by window ex3"] = summ(top, "win", "ex")
            out["top quintile by year ex3"] = summ(top, "year", "ex")
            out["top quintile in position (fc>0) vs not"] = summ(top.assign(inpos=top.fc > 0), "inpos", "ex")
            out["top quintile by coin"] = summ(top, "coin", "ex")
        bd = G[(G.dropbelow > 0) & G.vratio.notna()].copy()
        bd["prod"] = bd.dropbelow * bd.vratio
        rc = bd[bd.reg == "rising_calm"].copy()
        if len(rc) > 20:
            rc["pq"] = pd.qcut(rc["prod"], 3, labels=False, duplicates="drop")
            out[f"rising calm breakdown prod tercile ex {hz}b"] = summ(rc, "pq", "ex")
        if hz == 6:
            out["weekday ex6 by regime trend (Fri only)"] = summ(G[G.wd == 4], "trend", "ex")
            out["Friday ex6 by year"] = summ(G[G.wd == 4], "year", "ex")
            out["weekday x hour ex6 (Fri)"] = summ(G[G.wd == 4], "hour", "ex")
            out["rising calm breakdown by year ex6"] = summ(bd[bd.reg == "rising_calm"], "year", "ex")
    return out
