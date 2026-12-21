def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float)
            vr = v / v.shift(1).rolling(30).mean()
            r1 = c / c.shift(1) - 1
            r30 = c / c.shift(30) - 1
            rng = (b["high"] - b["low"]) / c
            vol30 = r1.rolling(30).std()
            fwd = c.shift(-6) / c - 1
            pos = b["postRebalance_current_allocation"].astype(float)
            ts = pd.to_datetime(b["timestamp"], utc=True)
            df = pd.DataFrame({"coin": coin, "w": w, "vr": vr, "r1": r1, "r30": r30, "rng": rng,
                               "z1": r1 / vol30, "fwd": fwd, "pos": pos,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"],
                               "hour": ts.dt.hour, "wd": ts.dt.weekday, "year": ts.dt.year,
                               "day": ts.dt.floor("D"), "i": np.arange(len(b))})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    G = A[(A["i"] % 6 == 0) & A["fwd"].notna()].copy()
    drift = G.groupby("coin")["fwd"].mean()
    usual = G.groupby("coin")["fwd"].std()
    G["un"] = G["fwd"] - G["coin"].map(drift)
    G["st"] = G["un"] / G["coin"].map(usual)

    def summ(g):
        n = len(g)
        if n < 5:
            return pd.Series({"n": n})
        d = g.groupby("day")["un"].sum()
        m = g["un"].mean()
        D = len(d)
        dev = g.groupby("day")["un"].apply(lambda x: (x - m).sum())
        se = np.sqrt((dev ** 2).sum() / n ** 2 * D / max(D - 1, 1))
        return pd.Series({"n": n, "days": D, "mean_un%": 100 * m, "t": m / se if se > 0 else np.nan,
                          "strength": g["st"].mean()})

    G["reg"] = G["trend"].astype(str) + " " + G["agit"].astype(str)
    G["vrq"] = pd.cut(G["vr"], [0, 0.7, 1, 1.5, 2, 3, 1e9])
    G["up"] = np.where(G["r1"] > 0, "up", "down")
    out = {}
    out["all by regime"] = G.groupby("reg").apply(summ)
    out["up/down x vr bin, all regimes"] = G.groupby(["up", "vrq"]).apply(summ)
    H = G[G["vr"] >= 2]
    out["heavy vol (vr>=2) by up/down x regime"] = H.groupby(["up", "reg"]).apply(summ)
    G["zq"] = pd.qcut(G["z1"], 8)
    out["by last-bar z move"] = G.groupby("zq").apply(summ)
    out["by hour"] = G.groupby("hour").apply(summ)
    out["by weekday"] = G.groupby("wd").apply(summ)
    G["r30q"] = pd.qcut(G["r30"], 6)
    out["by 5d return, rising"] = G[G["trend"] == "rising"].groupby("r30q").apply(summ)
    out["by 5d return, not rising"] = G[G["trend"] != "rising"].groupby("r30q").apply(summ)
    out["by year"] = G.groupby("year").apply(summ)
    return out
