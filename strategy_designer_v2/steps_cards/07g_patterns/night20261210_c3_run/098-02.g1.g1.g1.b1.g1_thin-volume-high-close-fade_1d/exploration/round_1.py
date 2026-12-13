import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    H = 2
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            o = b["open"].astype(float); v = b["volume"].astype(float)
            r1 = c.pct_change()
            sd20 = r1.rolling(20).std().shift(1)
            rng = (h - l).replace(0, np.nan)
            f = pd.DataFrame({
                "coin": coin, "win": w,
                "cl": (c - l) / rng,
                "vr": v / v.rolling(20).mean().shift(1),
                "r1s": r1 / sd20,
                "r3s": c.pct_change(3) / (sd20 * np.sqrt(3)),
                "r10s": c.pct_change(10) / (sd20 * np.sqrt(10)),
                "body": (c - o) / rng,
                "uwick": (h - np.maximum(c, o)) / rng,
                "rngs": (rng / c) / sd20,
                "dist_hi20": c / h.rolling(20).max() - 1,
                "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                "yr": pd.to_datetime(b["timestamp"]).dt.year,
                "fwd": c.shift(-H) / c - 1,
                "fwd5": c.shift(-5) / c - 1,
                "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm"),
                "fc": b["forecast"].astype(float),
                "pos": b["postRebalance_current_allocation"].astype(float),
                "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
            })
            f["grid"] = (np.arange(len(f)) % H) == 0
            f["sdfwd_norm"] = sd20 * np.sqrt(2)
            rows.append(f)
    A = pd.concat(rows, ignore_index=True)
    # drift per coin: mean of non-overlapping 2-bar returns over all windows
    drift = A[A.grid].groupby("coin")["fwd"].mean()
    A["ex"] = A["fwd"] - A["coin"].map(drift)
    A["sex"] = -A["ex"]  # short-side gain
    G = A[A.grid & A.rc & A.fwd.notna()].copy()
    out = {}
    out["n_grid_rc"] = len(G)
    out["mean_short_excess_all_rc"] = G.sex.mean()
    def dec(col, q=5):
        g = G.dropna(subset=[col]).copy()
        g["b"] = pd.qcut(g[col], q, labels=False, duplicates="drop")
        t = g.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), n=("sex", "size"),
                               mean=("sex", "mean"), sd=("sex", "std"))
        t["t"] = t["mean"] / (t["sd"] / np.sqrt(t["n"]))
        return t.drop(columns="sd")
    for col in ["cl", "vr", "r1s", "r3s", "r10s", "body", "uwick", "rngs", "dist_hi20"]:
        out["q_" + col] = dec(col)
    wd = G.groupby("wd")["sex"].agg(["size", "mean", "std"])
    wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["size"]))
    out["weekday"] = wd
    yr = G.groupby("yr")["sex"].agg(["size", "mean"])
    out["year"] = yr
    # interaction: cl high x vr low
    G["clhi"] = G.cl > 0.5; G["vrlo"] = G.vr < 1
    it = G.groupby(["clhi", "vrlo"])["sex"].agg(["size", "mean", "std"])
    it["t"] = it["mean"] / (it["std"] / np.sqrt(it["size"]))
    out["cl_x_vr"] = it
    # book on rising calm days
    D = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            d = d.copy(); d["coin"] = coin; d["win"] = w; D.append(d)
    D = pd.concat(D)
    out["book_ret_mean_bps_all_days"] = D.book_return.mean() * 1e4
    # trades
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): t = t.copy(); t["coin"] = coin; T.append(t)
    T = pd.concat(T)
    out["trades_n"] = len(T)
    out["trade_gross_mean_pct"] = T.profit_loss_percent.mean()
    out["trade_net_mean_pct"] = T.net_profit_loss_percent.mean()
    out["trade_dur_days_mean"] = (T.duration_minutes / 1440).mean()
    T["dur"] = (T.duration_minutes / 1440).round()
    out["trade_by_dur"] = T.groupby(T.dur.clip(upper=8))[["profit_loss_percent", "net_profit_loss_percent"]].agg(["size", "mean"])
    return out
