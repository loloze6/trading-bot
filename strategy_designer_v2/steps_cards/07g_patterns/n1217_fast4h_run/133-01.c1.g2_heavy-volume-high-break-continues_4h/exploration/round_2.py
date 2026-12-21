def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            if len(b) < 60: continue
            ph = b["high"].shift(1).rolling(6).max()
            pl = b["low"].shift(1).rolling(6).min()
            vr = b["volume"] / b["volume"].shift(1).rolling(30).mean()
            atr = (b["high"] - b["low"]).shift(1).rolling(30).mean()
            for h in (3, 6, 12):
                fwd = b["close"].shift(-h) / b["close"] - 1
                idx = np.arange(0, len(b), 3)
                d = pd.DataFrame({
                    "coin": coin, "win": w, "h": h,
                    "ts": pd.to_datetime(b["timestamp"].iloc[idx].values),
                    "hi": b["high"].iloc[idx].values, "lo": b["low"].iloc[idx].values,
                    "c": b["close"].iloc[idx].values, "ph": ph.iloc[idx].values, "pl": pl.iloc[idx].values,
                    "vr": vr.iloc[idx].values, "atr": atr.iloc[idx].values,
                    "fwd": fwd.iloc[idx].values,
                    "trend": b["regime_trend"].iloc[idx].values, "agit": b["regime_agitation"].iloc[idx].values,
                })
                if h > 3:
                    d = d.iloc[::h // 3]
                rows.append(d)
    D = pd.concat(rows, ignore_index=True).dropna(subset=["fwd", "ph", "pl", "vr", "atr"])
    D["u"] = D["fwd"] - D.groupby(["coin", "h"])["fwd"].transform("mean")
    D["day"] = D["ts"].dt.floor("D")
    D["year"] = D["ts"].dt.year
    D["wn"] = D["win"].str[1:].astype(int)
    D["half"] = np.where(D["wn"] <= 12, "w1-12", "w13-18")
    def stats(g):
        x = g["u"].values; n = len(x)
        if n < 20: return pd.Series({"n": n})
        m = x.mean()
        ds = pd.Series(x - m).groupby(g["day"].values).sum(); G = len(ds)
        se = np.sqrt(G / (G - 1) * (ds ** 2).sum()) / n
        lo, hi = np.quantile(x, [0.05, 0.95]); xt = np.clip(x, lo, hi)
        return pd.Series({"n": n, "days": G, "mean_u_pct": 100 * m, "t": m / se,
                          "median_u_pct": 100 * np.median(x), "winsor_u_pct": 100 * xt.mean(),
                          "share_pos": (x > 0).mean()})
    out = {}
    B = D[D["c"] > D["ph"]].copy()
    B["depth"] = (B["c"] - B["ph"]) / B["atr"]
    B["dq"] = pd.qcut(B["depth"], 4, labels=["d1", "d2", "d3", "d4"])
    B["vq"] = pd.qcut(B["vr"], 4, labels=["v1", "v2", "v3", "v4"])
    out["up_depth_by_h"] = B.groupby(["h", "dq"]).apply(stats)
    B3 = B[B["h"] == 3]
    out["up_depth_vol_h3"] = B3.groupby(["dq", "vq"]).apply(stats)["mean_u_pct"].unstack()
    out["up_top_depth_by_half"] = B3[B3["dq"] == "d4"].groupby("half").apply(stats)
    out["up_top_depth_by_coin"] = B3[B3["dq"] == "d4"].groupby("coin").apply(stats)[["n", "mean_u_pct", "t", "median_u_pct"]]
    out["up_top_depth_by_regime"] = B3[B3["dq"] == "d4"].groupby(["trend", "agit"]).apply(stats)[["n", "mean_u_pct", "t", "median_u_pct"]]
    out["up_depth_corr_h3"] = pd.Series({"spearman_depth_u": B3[["depth", "u"]].corr("spearman").iloc[0, 1],
                                         "spearman_vr_u": B3[["vr", "u"]].corr("spearman").iloc[0, 1], "n": len(B3)})
    S = D[(D["hi"] > D["ph"]) & (D["c"] <= D["ph"]) & (D["h"] == 3)].copy()
    S["reclaim"] = (S["ph"] - S["c"]) / S["atr"]
    S["rq"] = pd.qcut(S["reclaim"], 4, labels=["r1", "r2", "r3", "r4"])
    out["sweep_high_reclaim_robust"] = S.groupby(["rq"]).apply(stats)
    out["sweep_high_r1_by_half"] = S[S["rq"] == "r1"].groupby("half").apply(stats)
    return out
