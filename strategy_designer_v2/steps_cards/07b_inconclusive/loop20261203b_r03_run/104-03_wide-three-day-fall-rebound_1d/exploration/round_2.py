import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            hi = b["high"]; lo = b["low"]
            b["ratio"] = (hi.rolling(3).max() - lo.rolling(3).min()) / (hi - lo).rolling(20).mean()
            b["ratio1"] = (hi - lo) / (hi - lo).rolling(20).mean()
            b["r3"] = b["close"] / b["close"].shift(3) - 1
            b["ra"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["f5"] = b["close"].shift(-5) / b["close"] - 1
            rows.append(b[["coin","win","pos","day","ratio","ratio1","r3","ra","f5"]])
    df = pd.concat(rows, ignore_index=True)
    g0 = df[df["pos"] % 5 == 0]
    drift = g0.groupby("coin")["f5"].mean()
    df["x5"] = df["f5"] - df["coin"].map(drift)
    out = {}
    # all five grid offsets (each a separate non-overlapping grid), rise vs fall side
    tab = []
    for off in range(5):
        g = df[(df["pos"] % 5 == off) & df["ra"]].dropna(subset=["x5", "ratio"])
        for side, sub in [("rise", g[g["r3"] > 0]), ("fall", g[g["r3"] < 0])]:
            sl = stats.linregress(sub["ratio"], sub["x5"])
            rho = stats.spearmanr(sub["ratio"], sub["x5"]).correlation
            tab.append(pd.Series({"n": len(sub), "mean_x": sub["x5"].mean(), "slope": sl.slope,
                                  "t_slope": sl.slope / sl.stderr, "spearman": rho}, name=f"off{off}_{side}"))
    out["grid_offsets"] = pd.DataFrame(tab)
    # rise side, grid 0: multi-day range vs single-day range together
    g = df[(df["pos"] % 5 == 0) & df["ra"] & (df["r3"] > 0)].dropna(subset=["x5", "ratio", "ratio1"])
    X = np.column_stack([np.ones(len(g)), g["ratio"], g["ratio1"]])
    beta, *_ = np.linalg.lstsq(X, g["x5"].values, rcond=None)
    res = g["x5"].values - X @ beta
    cov = np.linalg.inv(X.T @ X) * (res @ res) / (len(g) - 3)
    out["rise_ratio3_vs_ratio1"] = pd.Series({"b_ratio3": beta[1], "t_ratio3": beta[1] / np.sqrt(cov[1, 1]),
                                              "b_ratio1": beta[2], "t_ratio1": beta[2] / np.sqrt(cov[2, 2]),
                                              "corr_r3_r1": np.corrcoef(g["ratio"], g["ratio1"])[0, 1]})
    # rise side by window (grid 0)
    g["half"] = np.where(g["ratio"] > g["ratio"].median(), "wide", "narrow")
    out["rise_by_window"] = g.groupby(["win", "half"])["x5"].agg(["size", "mean"]).unstack(1)
    return out
