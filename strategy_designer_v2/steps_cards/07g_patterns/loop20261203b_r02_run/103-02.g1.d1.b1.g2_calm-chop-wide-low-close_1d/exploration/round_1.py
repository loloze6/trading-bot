def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            b["ts"] = pd.to_datetime(b["timestamp"], utc=True, errors="coerce")
            rng = b["high"] - b["low"]
            b["rr"] = rng / rng.rolling(20, min_periods=20).mean()
            b["cloc"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["ret1"] = b["close"].pct_change()
            b["ret5p"] = b["close"] / b["close"].shift(5) - 1
            b["ret20p"] = b["close"] / b["close"].shift(20) - 1
            b["vol20"] = b["ret1"].rolling(20, min_periods=20).std()
            b["z1"] = b["ret1"] / b["vol20"].shift(1)
            b["vr"] = b["volume"] / b["volume"].rolling(20, min_periods=20).mean()
            b["dist_hi20"] = b["close"] / b["high"].rolling(20, min_periods=20).max() - 1
            for h in (2, 5):
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            b["pos"] = np.arange(len(b))
            b["coin"] = coin; b["win"] = w
            b["wd"] = b["ts"].dt.weekday
            b["yr"] = b["ts"].dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # drift per coin, grid over all windows
    out = {}
    for h in (2, 5):
        g = B[B["pos"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        B[f"x{h}"] = B[f"f{h}"] - B["coin"].map(drift)
    cc = B[(B["regime_trend"] == "choppy") & (B["regime_agitation"] == "calm")]
    out["cc_bars_share"] = len(cc) / len(B)
    def tab(df, col, h, q=5):
        g = df[(df["pos"] % h == 0)].dropna(subset=[col, f"x{h}"])
        g = g.assign(bin=pd.qcut(g[col], q, labels=False, duplicates="drop"))
        r = g.groupby("bin")[f"x{h}"].agg(["count", "mean"])
        r["t"] = g.groupby("bin")[f"x{h}"].apply(lambda s: s.mean() / (s.std() / np.sqrt(len(s))))
        r["lo"] = g.groupby("bin")[col].min()
        sl = stats.linregress(g[col], g[f"x{h}"])
        r.loc["slope_t"] = [len(g), sl.slope, sl.slope / sl.stderr, np.nan]
        return r
    for col in ["rr", "cloc", "z1", "ret5p", "ret20p", "vr", "dist_hi20", "vol20"]:
        out[f"{col}_x2"] = tab(cc, col, 2)
        out[f"{col}_x5"] = tab(cc, col, 5)
    g = cc[cc["pos"] % 2 == 0]
    out["wd_x2"] = g.groupby("wd")["x2"].agg(["count", "mean", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))])
    out["yr_x2"] = g.groupby("yr")["x2"].agg(["count", "mean", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))])
    out["coin_x2"] = g.groupby("coin")["x2"].agg(["count", "mean", lambda s: s.mean()/(s.std()/np.sqrt(len(s)))])
    # book: when long vs not in cc
    g5 = cc[cc["pos"] % 2 == 0].copy()
    g5["held"] = g5["postRebalance_current_allocation"] > 0
    out["held_x2"] = g5.groupby("held")["x2"].agg(["count", "mean"])
    return out
