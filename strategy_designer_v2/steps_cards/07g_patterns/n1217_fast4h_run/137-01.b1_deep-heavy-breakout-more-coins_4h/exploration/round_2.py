def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        grids = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; v = b["volume"]
            b["fwd3"] = c.shift(-3) / c - 1
            b["fwd6"] = c.shift(-6) / c - 1
            b["fwd12"] = c.shift(-12) / c - 1
            ret1 = c / c.shift(1) - 1
            ph = h.shift(1).rolling(6).max()
            rng = (h - l).shift(1).rolling(30).mean()
            b["depth"] = (c - ph) / rng
            b["volr"] = v / v.shift(1).rolling(30).mean()
            sd = ret1.shift(1).rolling(30).std()
            b["z6"] = (c / c.shift(6) - 1) / (sd * np.sqrt(6))
            b["held"] = b["postRebalance_current_allocation"]
            b["coin"] = coin; b["win"] = w
            grids.append(b.iloc[::3].copy())
        G = pd.concat(grids)
        for k in ["3", "6", "12"]:
            G["u" + k] = G["fwd" + k] - G["fwd" + k].mean()
        rows.append(G)
    A = pd.concat(rows).dropna(subset=["u3"])
    A["ts"] = pd.to_datetime(A["timestamp"])
    A["day"] = A["ts"].dt.floor("D").astype("int64")
    A["year"] = A["ts"].dt.year
    A["wn"] = A["win"].str[1:].astype(int)
    A["half"] = np.where(A["wn"] <= 12, "w1-w12", "w13-w18")
    A["reg"] = A["regime_trend"].astype(str) + " " + A["regime_agitation"].astype(str)

    def summ(df, col="u3"):
        d = df.dropna(subset=[col])
        n = len(d)
        if n < 30: return pd.Series({"n": n, "mean%": np.nan, "t": np.nan})
        D = d["day"].nunique()
        m = d[col].mean()
        dev = (d[col] - m).groupby(d["day"]).sum()
        se = np.sqrt((dev**2).sum() * D / (D - 1)) / n
        return pd.Series({"n": n, "days": D, "mean%": 100 * m, "t": m / se})

    out = {}
    B = A[(A["depth"] > 0) & A["volr"].notna()].copy()
    B["lp"] = np.log(B["depth"]) + np.log(B["volr"])
    B["pq"] = pd.qcut(B["lp"], 6, labels=False)
    for k in ["u3", "u6", "u12"]:
        out["breakout depth*vol sextile " + k] = B.groupby("pq").apply(lambda d: summ(d, k)).round(3)
    B["dq"] = pd.qcut(B["depth"], 3, labels=False)
    B["vq"] = pd.qcut(B["volr"], 3, labels=False)
    T = B[(B["dq"] == 2) & (B["vq"] == 2)]
    out["deep&heavy by half u3"] = T.groupby("half").apply(summ).round(3)
    out["deep&heavy by trend u3"] = T.groupby("regime_trend").apply(summ).round(3)
    out["deep&heavy by agitation u3"] = T.groupby("regime_agitation").apply(summ).round(3)
    out["deep&heavy by coin u3"] = T.groupby("coin").apply(summ).round(3)
    out["deep&heavy median u3 %, share>0"] = pd.Series({"median%": 100*T["u3"].median(), "share_pos": (T["fwd3"] > 0).mean(), "trim5% mean%": 100*T["u3"].clip(T["u3"].quantile(.05), T["u3"].quantile(.95)).mean()}).round(3)
    out["deep&heavy book held share"] = float((T["held"] > 0).mean())
    # one-day z U shape stability
    A["z6q"] = pd.qcut(A["z6"], 10, labels=False, duplicates="drop")
    A["zb"] = np.where(A["z6q"] <= 1, "low", np.where(A["z6q"] >= 9, "high", np.where(A["z6q"].between(5, 7), "mid-up", "other")))
    out["1d z bucket x half u6"] = A.groupby(["zb", "half"]).apply(lambda d: summ(d, "u6")).round(3)
    out["1d z low bucket by trend u6"] = A[A["zb"] == "low"].groupby("regime_trend").apply(lambda d: summ(d, "u6")).round(3)
    out["1d z mid-up by trend u6"] = A[A["zb"] == "mid-up"].groupby("regime_trend").apply(lambda d: summ(d, "u6")).round(3)
    return out
