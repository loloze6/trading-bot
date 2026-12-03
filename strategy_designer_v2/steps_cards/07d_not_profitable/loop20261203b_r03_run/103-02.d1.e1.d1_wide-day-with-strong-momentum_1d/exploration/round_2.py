import pandas as pd, numpy as np

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["pos"] = b["postRebalance_current_allocation"].fillna(0)
            v = b["postRebalance_total_value"]
            b["book_next"] = v.shift(-1) / v - 1
            b["coin_next"] = c.shift(-1) / c - 1
            b["fwd3"] = c.shift(-3) / c - 1
            b["r1"] = c.pct_change()
            b["rng"] = (b["high"] - b["low"]) / c
            b["sd20"] = b["r1"].rolling(20).std()
            b["ratio"] = b["rng"] / b["sd20"]
            b["rise20"] = c / c.shift(20) - 1
            b["dd20"] = c / c.rolling(20).max() - 1
            b["coin"] = coin; b["win"] = w
            b["pos_i"] = np.arange(len(b))
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    R = B[B["inreg"] & B["book_next"].notna()].copy()
    out = {}
    mean3 = {}
    for coin, wins in data["bars"].items():
        s = []
        for w, b in wins.items():
            c = b["close"].reset_index(drop=True)
            idx = np.arange(0, len(c) - 3, 3)
            s += list(c.values[idx + 3] / c.values[idx] - 1)
        mean3[coin] = np.mean(s)
    # deepest fall episode
    daily = R.groupby(["win", "timestamp"]).agg(book=("book_next", "mean")).reset_index().sort_values(["win", "timestamp"]).reset_index(drop=True)
    ch = (1 + daily["book"]).cumprod()
    dd = ch / ch.cummax() - 1
    trough = dd.idxmin()
    peak = ch[:trough + 1].idxmax()
    ep = daily.loc[peak + 1:trough, ["win", "timestamp"]]
    E = R.merge(ep, on=["win", "timestamp"])
    out["fall_depth_days"] = pd.Series({"depth": dd.min(), "days": trough - peak, "win": str(daily.loc[trough, "win"])})
    out["fall_by_coin"] = E.groupby("coin").agg(n=("book_next", "size"), book_sum=("book_next", "sum"), pos=("pos", "mean"), coin_sum=("coin_next", "sum"), dd20=("dd20", "mean"), rise20=("rise20", "mean"), ratio=("ratio", "mean"))
    # 2x2: ratio wide/narrow x dd20 shallow/deep, all regime bars on grid
    G = R[(R["pos_i"] % 3 == 0) & R["fwd3"].notna() & R["ratio"].notna() & R["dd20"].notna()].copy()
    G["ex3"] = G["fwd3"] - G["coin"].map(mean3)
    medr = G["ratio"].median()
    G["wide"] = np.where(G["ratio"] > medr, "wide", "narrow")
    G["near"] = np.where(G["dd20"] > -0.10, "near_high", "deep")
    t = G.groupby(["wide", "near"]).agg(n=("ex3", "size"), fwd3=("fwd3", "mean"), ex3=("ex3", "mean"), sd=("ex3", "std"))
    t["t"] = t["ex3"] / (t["sd"] / np.sqrt(t["n"]))
    out["2x2_ratio_dd20"] = t
    G["up"] = np.where(G["rise20"] > 0.05, "rise20_up", "rise20_flat")
    t2 = G.groupby(["wide", "up"]).agg(n=("ex3", "size"), ex3=("ex3", "mean"), sd=("ex3", "std"))
    t2["t"] = t2["ex3"] / (t2["sd"] / np.sqrt(t2["n"]))
    out["2x2_ratio_rise20"] = t2
    # slope of ex3 on ratio inside near_high vs deep
    res = {}
    for k, g in G.groupby("near"):
        x = g["ratio"]; y = g["ex3"]
        bt = np.cov(x, y)[0, 1] / x.var()
        e = y - y.mean() - bt * (x - x.mean())
        se = np.sqrt((e ** 2).sum() / (len(g) - 2) / ((x - x.mean()) ** 2).sum())
        res[k] = {"n": len(g), "slope": bt, "t": bt / se}
    out["slope_ratio_by_near"] = pd.DataFrame(res).T
    # simulated book: zero coin-days with dd20 <= -0.10 (and their book return), Calmar proxy
    def stats_(R2):
        d = R2.groupby(["win", "timestamp"])["bn"].mean().reset_index().sort_values(["win", "timestamp"])
        c2 = (1 + d["bn"]).cumprod()
        mdd = (c2 / c2.cummax() - 1).min()
        yr = c2.iloc[-1] ** (365 / len(d)) - 1
        return pd.Series({"mean": d.bn.mean(), "sharpe": d.bn.mean() / d.bn.std() * np.sqrt(365), "yr": yr, "mdd": mdd, "calmar": yr / -mdd})
    R["bn"] = R["book_next"]
    s0 = stats_(R)
    for thr in [-0.05, -0.10, -0.17]:
        R2 = R.copy(); R2.loc[R2["dd20"] <= thr, "bn"] = 0.0
        out[f"sim_out_dd20_le_{thr}"] = stats_(R2)
    R2 = R.copy(); R2.loc[R2["rise20"] <= 0, "bn"] = 0.0
    out["sim_out_rise20_le0"] = stats_(R2)
    out["sim_base"] = s0
    return out
