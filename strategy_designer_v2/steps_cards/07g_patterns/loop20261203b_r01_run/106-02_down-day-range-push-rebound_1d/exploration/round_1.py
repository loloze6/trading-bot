def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"]; h = b["high"]; l = b["low"]; o = b["open"]
            hi20 = h.rolling(20, min_periods=20).max(); lo20 = l.rolling(20, min_periods=20).min()
            rng = hi20 - lo20
            d = pd.DataFrame({
                "coin": coin, "win": w,
                "pos": np.arange(len(b)),
                "ret1": c / c.shift(1) - 1,
                "ret5": c / c.shift(5) - 1,
                "ret10": c / c.shift(10) - 1,
                "rangepos": (c - lo20) / rng,
                "fallrng": (c.shift(1) - c).clip(lower=0) / rng,
                "clv": (c - l) / (h - l).replace(0, np.nan),
                "width": (h - l) / c,
                "vol20": (c / c.shift(1) - 1).rolling(20, min_periods=10).std(),
                "volrel": b["volume"] / b["volume"].rolling(20, min_periods=10).mean(),
                "fwd3": c.shift(-3) / c - 1,
                "fwd1": c.shift(-1) / c - 1,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "ca": (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated"),
                "fc": b["forecast"],
            })
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    drift = A[A.pos % 3 == 0].groupby("coin")["fwd3"].mean()
    A["ex3"] = A["fwd3"] - A["coin"].map(drift)
    A["z"] = A["ret1"] / A["vol20"]
    G = A[(A.pos % 3 == 0) & A.ca & A.ex3.notna()].copy()
    out = {}
    out["n grid CA"] = len(G)
    out["CA mean ex3, t"] = f"{G.ex3.mean():.4f}, t {stats.ttest_1samp(G.ex3,0).statistic:.2f}"
    def q(col, k=5, sub=None):
        S = G if sub is None else sub
        S = S.dropna(subset=[col])
        S = S.assign(qq=pd.qcut(S[col].rank(method="first"), k, labels=False))
        r = S.groupby("qq").agg(lo=(col, "min"), hi=(col, "max"), n=("ex3", "size"), mean=("ex3", "mean"), sd=("ex3", "std"))
        r["t"] = r["mean"] / (r["sd"] / np.sqrt(r["n"]))
        top, bot = S[S.qq == k-1].ex3, S[S.qq == 0].ex3
        r.loc["top-bot", "mean"] = top.mean() - bot.mean()
        r.loc["top-bot", "t"] = stats.ttest_ind(top, bot, equal_var=False).statistic
        return r.round(4)
    for col in ["ret1", "z", "ret5", "ret10", "rangepos", "clv", "width", "vol20", "volrel"]:
        out["q " + col] = q(col)
    dn = G[G.ret1 < 0]; up = G[G.ret1 > 0]
    out["down: rangepos"] = q("rangepos", 4, dn)
    out["up: rangepos"] = q("rangepos", 4, up)
    out["down: clv"] = q("clv", 4, dn)
    out["down: ret10"] = q("ret10", 4, dn)
    out["weekday"] = G.groupby("wd").ex3.agg(["size", "mean", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))]).round(4)
    out["year"] = G.groupby("yr").ex3.agg(["size", "mean"]).round(4)
    out["window"] = G.groupby("win").ex3.agg(["size", "mean"]).round(4)
    out["coin"] = G.groupby("coin").ex3.agg(["size", "mean"]).round(4)
    return out
