def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); v = b["volume"].astype(float)
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b))})
            d["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d["z1"] = r1 / vol20
            d["vr"] = v / v.shift(1).rolling(20).mean()
            rng = (b["high"] - b["low"]).astype(float).replace(0, np.nan)
            d["clv"] = (c - b["low"]) / rng
            d["rngz"] = (rng / c) / vol20
            for h in (1, 2, 3, 5, 10):
                d[f"f{h}"] = c.shift(-h) / c - 1
            d["ca"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            d["alloc"] = b["postRebalance_current_allocation"].astype(float)
            d["bret"] = b["postRebalance_total_value"].astype(float).pct_change().shift(-1)
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin per horizon from non-overlapping grid of all windows
    drifts = {}
    for h in (1, 2, 3, 5, 10):
        gg = D[D["pos"] % h == 0].dropna(subset=[f"f{h}"])
        drifts[h] = gg.groupby("coin")[f"f{h}"].mean()
    for h in (1, 2, 3, 5, 10):
        D[f"s{h}"] = -(D[f"f{h}"] - D["coin"].map(drifts[h]))
    C = D[D["ca"]].copy()
    out = {}
    def daysum_t(x, col):
        x = x.dropna(subset=[col])
        s = x.groupby("day")[col].sum()
        if len(s) < 3: return (len(x), len(s), np.nan, np.nan)
        return (len(x), len(s), x[col].mean(), s.mean() / (s.std() / np.sqrt(len(s))))
    res = {}
    for lab, m in [("z1>=2", C["z1"] >= 2), ("1<=z1<2", (C["z1"] >= 1) & (C["z1"] < 2)), ("z1>=1", C["z1"] >= 1),
                   ("z1<=-1", C["z1"] <= -1), ("all CA", C["z1"].notna())]:
        for h in (1, 3, 5, 10):
            res[(lab, h)] = daysum_t(C[m], f"s{h}")
    out["CA every bar short dev by situation, horizon (n, days, mean, t)"] = pd.DataFrame(res, index=["n", "days", "mean", "t"]).T
    U = C[C["z1"] >= 1].copy()
    res2 = {}
    for lab, m in [("vr high", U["vr"] > U["vr"].median()), ("vr low", U["vr"] <= U["vr"].median()),
                   ("clv<0.6", U["clv"] < 0.6), ("clv>=0.6", U["clv"] >= 0.6),
                   ("range high", U["rngz"] > U["rngz"].median()), ("range low", U["rngz"] <= U["rngz"].median())]:
        for h in (3, 5):
            res2[(lab, h)] = daysum_t(U[m], f"s{h}")
    out["CA up days z1>=1 splits (n, days, mean, t)"] = pd.DataFrame(res2, index=["n", "days", "mean", "t"]).T
    out["CA up days spearman s5"] = U[["s5", "z1", "vr", "clv", "rngz"]].corr(method="spearman")["s5"]
    # book: trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): T.append(t.assign(coin=coin, win=w))
    if T:
        T = pd.concat(T, ignore_index=True)
        out["trades"] = pd.Series({"n": len(T), "mean_net": T["net_profit_loss_percent"].mean(),
                                   "share_pos": (T["net_profit_loss_percent"] > 0).mean(),
                                   "t": stats.ttest_1samp(T["net_profit_loss_percent"], 0).statistic})
        out["trades by window"] = T.groupby("win")["net_profit_loss_percent"].agg(["count", "mean"])
        out["trades by coin"] = T.groupby("coin")["net_profit_loss_percent"].agg(["count", "mean"])
    return out
