import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            df = pd.DataFrame({
                "coin": coin, "win": w,
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "fwd5": c.shift(-5) / c - 1,
                "ret1": r1,
                "ret5": c / c.shift(5) - 1,
                "ret20": c / c.shift(20) - 1,
                "vr": r1.rolling(10).std() / r1.rolling(90, min_periods=60).std(),
                "sd20": r1.rolling(20).std(),
                "nearhi": c / c.rolling(20).max() - 1,
                "ma50": c / c.rolling(50).mean() - 1,
                "clv": (c - b["low"]) / (b["high"] - b["low"]).replace(0, np.nan),
                "rng": (b["high"] - b["low"]) / c,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "fc": b["forecast"],
            })
            df["rngz"] = df["rng"] / df["rng"].rolling(20).mean()
            df["ret5z"] = df["ret5"] / (df["sd20"] * np.sqrt(5))
            df["ret20z"] = df["ret20"] / (df["sd20"] * np.sqrt(20))
            df["pos"] = np.arange(len(df))
            df["grid"] = df["pos"] % 5 == 0
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    drift = A[A.grid].groupby("coin")["fwd5"].mean()
    A["ex5"] = A["fwd5"] - A["coin"].map(drift)
    G = A[A.grid & A.rc & A.ex5.notna()].copy()
    out = {"n_grid_rc": len(G), "mean_ex5_rc": G.ex5.mean(),
           "t_ex5_rc": stats.ttest_1samp(G.ex5, 0).statistic,
           "rc_share_by_coin": A.groupby("coin")["rc"].mean()}
    res = []
    for f in ["vr", "ret1", "ret5z", "ret20z", "nearhi", "ma50", "clv", "rngz", "sd20"]:
        g = G.dropna(subset=[f])
        q = pd.qcut(g[f], 4, labels=False, duplicates="drop")
        m = g.groupby(q)["ex5"].mean()
        hi, lo = g[q == q.max()].ex5, g[q == 0].ex5
        rho, p = stats.spearmanr(g[f], g.ex5)
        res.append({"feat": f, "q1": m.iloc[0], "q2": m.iloc[1], "q3": m.iloc[2], "q4": m.iloc[-1],
                    "t_q4_q1": stats.ttest_ind(hi, lo, equal_var=False).statistic, "rho": rho, "p": p, "n": len(g)})
    out["quartiles"] = pd.DataFrame(res).set_index("feat")
    out["weekday"] = G.groupby("wd")["ex5"].agg(["mean", "count"])
    out["by_win"] = G.groupby("win")["ex5"].agg(["mean", "count"])
    out["vr_by_coin_rho"] = G.dropna(subset=["vr"]).groupby("coin").apply(lambda g: stats.spearmanr(g.vr, g.ex5)[0])
    return out
