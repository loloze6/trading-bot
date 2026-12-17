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
            rng = (ph - pl)
            atr = (b["high"] - b["low"]).shift(1).rolling(30).mean()
            for h in (3, 6):
                fwd = b["close"].shift(-h) / b["close"] - 1
                idx = np.arange(0, len(b), h)
                d = pd.DataFrame({
                    "coin": coin, "win": w, "h": h,
                    "ts": pd.to_datetime(b["timestamp"].iloc[idx].values),
                    "o": b["open"].iloc[idx].values, "hi": b["high"].iloc[idx].values,
                    "lo": b["low"].iloc[idx].values, "c": b["close"].iloc[idx].values,
                    "ph": ph.iloc[idx].values, "pl": pl.iloc[idx].values,
                    "vr": vr.iloc[idx].values, "atr": atr.iloc[idx].values,
                    "fwd": fwd.iloc[idx].values,
                    "trend": b["regime_trend"].iloc[idx].values,
                    "agit": b["regime_agitation"].iloc[idx].values,
                    "fc": b["forecast"].iloc[idx].values,
                })
                rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D.dropna(subset=["fwd"])
    drift = D.groupby(["coin", "h"])["fwd"].transform("mean")
    D["u"] = D["fwd"] - drift
    D["day"] = D["ts"].dt.floor("D")
    D["hour"] = D["ts"].dt.hour
    D = D.dropna(subset=["ph", "pl", "vr", "atr"])
    def sit(r):
        pass
    up_br = D["c"] > D["ph"]
    sw_hi = (D["hi"] > D["ph"]) & (D["c"] <= D["ph"])
    dn_br = D["c"] < D["pl"]
    sw_lo = (D["lo"] < D["pl"]) & (D["c"] >= D["pl"])
    D["sit"] = "inside"
    D.loc[sw_hi, "sit"] = "sweep_high"
    D.loc[sw_lo, "sit"] = "sweep_low"
    D.loc[sw_hi & sw_lo, "sit"] = "both_sweep"
    D.loc[up_br, "sit"] = "break_up"
    D.loc[dn_br, "sit"] = "break_down"

    def stats(g):
        x = g["u"].values; n = len(x)
        if n < 20: return pd.Series({"n": n})
        m = x.mean()
        ds = pd.Series(x - m).groupby(g["day"].values).sum()
        G = len(ds)
        se = np.sqrt(G / (G - 1) * (ds ** 2).sum()) / n
        return pd.Series({"n": n, "days": G, "mean_u_pct": 100 * m, "t": m / se,
                          "tot_pct": 100 * g["fwd"].mean()})
    out = {}
    out["by_situation"] = D.groupby(["h", "sit"]).apply(stats)
    # grading for sweeps: pierce depth and reclaim depth in ATR units
    S = D[D["sit"] == "sweep_high"].copy()
    S["pierce"] = (S["hi"] - S["ph"]) / S["atr"]
    S["reclaim"] = (S["ph"] - S["c"]) / S["atr"]
    L = D[D["sit"] == "sweep_low"].copy()
    L["pierce"] = (L["pl"] - L["lo"]) / L["atr"]
    L["reclaim"] = (L["c"] - L["pl"]) / L["atr"]
    for nm, X in (("sweep_high", S), ("sweep_low", L)):
        X3 = X[X["h"] == 3]
        out[nm + "_pierce_q"] = X3.groupby(pd.qcut(X3["pierce"], 4, duplicates="drop")).apply(stats)
        out[nm + "_reclaim_q"] = X3.groupby(pd.qcut(X3["reclaim"], 4, duplicates="drop")).apply(stats)
        out[nm + "_vol_q"] = X3.groupby(pd.qcut(X3["vr"], 4, duplicates="drop")).apply(stats)
    B = D[(D["h"] == 3) & D["sit"].isin(["break_up", "break_down"])].copy()
    B["depth"] = np.where(B["sit"] == "break_up", (B["c"] - B["ph"]), (B["pl"] - B["c"])) / B["atr"]
    out["break_depth_q"] = B.groupby(["sit", pd.qcut(B["depth"], 4, duplicates="drop")]).apply(stats)
    out["break_vol_q"] = B.groupby(["sit", pd.qcut(B["vr"], 4, duplicates="drop")]).apply(stats)
    D3 = D[D["h"] == 3]
    out["sit_by_regime"] = D3[D3["sit"].isin(["break_up", "break_down", "sweep_high", "sweep_low"])].groupby(["sit", "trend", "agit"]).apply(stats)
    out["all_by_regime"] = D3.groupby(["trend", "agit"]).apply(stats)
    out["all_by_hour"] = D3.groupby("hour").apply(stats)
    out["all_by_weekday"] = D3.groupby(D3["ts"].dt.weekday).apply(stats)
    return out
