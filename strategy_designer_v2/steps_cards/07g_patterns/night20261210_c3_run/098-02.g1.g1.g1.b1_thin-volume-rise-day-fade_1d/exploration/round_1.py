import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]; v = b["volume"]
            r1 = c.pct_change()
            b["r1"] = r1
            b["scaled"] = r1 / r1.abs().rolling(60, min_periods=20).mean().shift(1)
            rng = (h - l).replace(0, np.nan)
            b["cloc"] = (c - l) / rng
            b["vratio"] = v / v.rolling(20, min_periods=10).mean().shift(1)
            b["r5"] = c.pct_change(5)
            b["f2"] = c.shift(-2) / c - 1
            b["f1"] = c.shift(-1) / c - 1
            b["f5"] = c.shift(-5) / c - 1
            b["pos"] = b["postRebalance_current_allocation"]
            b["gain"] = b["pos"] * b["f1"]
            b["grid2"] = (np.arange(len(b)) % 2 == 0)
            b["coin"] = coin; b["win"] = w
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # coin mean 2d return over grid (all windows)
    g = B[B.grid2 & B.f2.notna()]
    cm = g.groupby("coin")["f2"].mean()
    B["ex2"] = -(B["f2"] - B["coin"].map(cm))  # short-direction excess
    R = B[B.rc & B.grid2 & B.ex2.notna()].copy()
    out = {}
    def summ(gr):
        return gr["ex2"].agg(["count", "mean"]).assign(
            t=gr["ex2"].apply(lambda x: x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan))
    R["q_scaled"] = pd.qcut(R["scaled"], 5, labels=False, duplicates="drop")
    R["q_cloc"] = pd.qcut(R["cloc"], 5, labels=False, duplicates="drop")
    R["q_vr"] = pd.qcut(R["vratio"], 5, labels=False, duplicates="drop")
    R["q_r5"] = pd.qcut(R["r5"], 5, labels=False, duplicates="drop")
    out["rc short-ex2 by scaled day rise quintile"] = summ(R.groupby("q_scaled"))
    out["by close location quintile"] = summ(R.groupby("q_cloc"))
    out["by volume ratio quintile"] = summ(R.groupby("q_vr"))
    out["by 5d return quintile"] = summ(R.groupby("q_r5"))
    out["by weekday"] = summ(R.groupby("wd"))
    sig = R[(R.r1 > 0) & (R.cloc > 0.5) & (R.vratio < 1)]
    non = R[~((R.r1 > 0) & (R.cloc > 0.5) & (R.vratio < 1))]
    out["signal vs non (count,mean)"] = pd.DataFrame({"sig": [len(sig), sig.ex2.mean()], "non": [len(non), non.ex2.mean()]})
    # f1 vs f2 on signal: is the move on day 1 or day 2
    sigall = B[B.rc & (B.r1 > 0) & (B.cloc > 0.5) & (B.vratio < 1)]
    out["signal fwd raw means f1,f2,f5"] = sigall[["f1", "f2", "f5"]].mean()
    # book: gain by position held, in rc days
    P = B[B.rc & B.f1.notna()]
    P["held"] = P.pos.abs() > 1e-6
    P["sigbar"] = (P.forecast < 0)
    out["book gain by held/signal bar"] = P.groupby(["held", "sigbar"])["gain"].agg(["count", "mean", "sum"])
    # days held since entry
    out["pos distribution"] = P.loc[P.held, "pos"].describe()
    # trades
    T = pd.concat([t for wins in data["trades"].values() for t in wins.values()], ignore_index=True)
    T["days"] = T["duration_minutes"] / 1440
    out["trades by duration days"] = T.groupby(T["days"].round().clip(upper=10))["profit_loss_percent"].agg(["count", "mean"])
    out["trades overall"] = T[["profit_loss_percent", "net_profit_loss_percent", "total_commission"]].describe()
    out["rc share by year ex2"] = summ(R.groupby(pd.to_datetime(R.timestamp).dt.year))
    return out
