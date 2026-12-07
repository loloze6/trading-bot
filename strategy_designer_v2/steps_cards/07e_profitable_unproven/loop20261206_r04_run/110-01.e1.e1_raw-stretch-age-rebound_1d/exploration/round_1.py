def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    # ---- book on regime days (per coin-day), position held at close x next close-to-close
    rows = []
    for c, ws in bars.items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            d = b.groupby("day").last().reset_index()
            d["nxt"] = d["close"].shift(-1) / d["close"] - 1
            d["pos"] = d["postRebalance_current_allocation"]
            d["val_next"] = d["postRebalance_total_value"].shift(-1) / d["postRebalance_total_value"] - 1
            d["inreg"] = (d["regime_trend"] == "falling") & (d["regime_agitation"] == "agitated")
            d["coin"] = c; d["window"] = w
            # features known at close
            rng = (d["high"] - d["low"])
            d["lowshadow"] = (np.minimum(d["open"], d["close"]) - d["low"])
            d["atr20"] = rng.rolling(20, min_periods=10).mean()
            d["shadow_n"] = d["lowshadow"] / d["atr20"]
            d["ret5p"] = d["close"] / d["close"].shift(5) - 1
            d["ret20p"] = d["close"] / d["close"].shift(20) - 1
            d["ret5f"] = d["close"].shift(-5) / d["close"] - 1
            d["year"] = d["day"].dt.year
            d["pos_in_w"] = np.arange(len(d))
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    R = D[D["inreg"] & D["nxt"].notna()].copy()
    R["gain"] = R["pos"] * R["nxt"]
    out["regime coin-days"] = len(R)
    out["mean pos in regime"] = float(R["pos"].mean())
    allmean = D.groupby("coin")["nxt"].mean()
    R["drift"] = R["pos"] * R["coin"].map(allmean)
    R["coin_excess"] = R["nxt"] - R["coin"].map(allmean)
    out["gain decomposition bps/coin-day"] = pd.Series({
        "gain": R["gain"].mean()*1e4, "from drift": R["drift"].mean()*1e4,
        "timing": (R["gain"]-R["drift"]).mean()*1e4,
        "coin nxt in regime": R["nxt"].mean()*1e4,
        "coin nxt all days": D["nxt"].mean()*1e4})
    g = R.groupby("coin").agg(n=("gain","size"), gain_bps=("gain", lambda x: x.mean()*1e4),
                              sumgain=("gain","sum"), coin_bps=("nxt", lambda x: x.mean()*1e4),
                              pos=("pos","mean"))
    out["by coin"] = g
    gw = R.groupby(["window"]).agg(n=("gain","size"), sumgain=("gain","sum"),
                                   coin_bps=("nxt", lambda x: x.mean()*1e4), coins=("coin","nunique"))
    out["by window"] = gw
    out["by year"] = R.groupby("year").agg(n=("gain","size"), sumgain=("gain","sum"),
                                         coin_bps=("nxt", lambda x: x.mean()*1e4))
    # concentration: top days
    s = R["gain"].sort_values(ascending=False)
    out["share of total gain from top 10 / 30 coin-days"] = f"{s.head(10).sum()/s.sum():.2f} / {s.head(30).sum()/s.sum():.2f}; total {s.sum():.3f}"
    # coin next-day return in regime vs features (grid 5d non-overlapping)
    G = R[R["pos_in_w"] % 5 == 0].dropna(subset=["ret5f"]).copy()
    G["ex5"] = G["ret5f"] - G["coin"].map(D[D["pos_in_w"]%5==0].groupby("coin")["ret5f"].mean())
    res = {}
    for f in ["shadow_n", "ret5p", "ret20p"]:
        x = G.dropna(subset=[f])
        if len(x) > 20:
            r, p = stats.spearmanr(x[f], x["ex5"])
            q = pd.qcut(x[f], 3, labels=False, duplicates="drop")
            m = x.groupby(q)["ex5"].mean()*100
            res[f] = pd.Series({"n": len(x), "spearman": r, "p": p, "q0%": m.iloc[0], "q1%": m.iloc[1], "q2%": m.iloc[-1]})
    out["5d excess vs features (grid, in regime)"] = pd.DataFrame(res).T
    out["grid in-regime 5d ret mean % / t / n"] = f"{G['ret5f'].mean()*100:.2f} / {stats.ttest_1samp(G['ret5f'],0).statistic:.2f} / {len(G)}"
    return out
