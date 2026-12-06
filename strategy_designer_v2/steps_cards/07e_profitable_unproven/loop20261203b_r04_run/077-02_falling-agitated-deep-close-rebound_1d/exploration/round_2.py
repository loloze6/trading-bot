def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars = data["bars"]
    rows = []
    for coin, ws in bars.items():
        for w, df in ws.items():
            d = df.reset_index(drop=True).copy()
            d["coin"] = coin; d["win"] = w
            d["ret"] = d["close"].pct_change()
            d["sd20"] = d["ret"].rolling(20).std()
            d["hh20"] = d["high"].rolling(20).max()
            d["depth"] = (d["close"] - d["hh20"]) / d["hh20"] / d["sd20"]
            d["drop1"] = d["ret"] / d["sd20"]
            d["r3d"] = (d["close"] / d["close"].shift(3) - 1) / (d["sd20"] * np.sqrt(3))
            d["clv"] = (d["close"] - d["low"]) / (d["high"] - d["low"])
            for h in [1, 2, 3, 5]:
                d[f"f{h}"] = d["close"].shift(-h) / d["close"] - 1
            d["pos"] = np.arange(len(d))
            d["inreg"] = (d["regime_trend"] == "falling") & (d["regime_agitation"] == "agitated")
            d["gain"] = d["postRebalance_current_allocation"] * d["f1"]
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    res = []
    for h in [1, 2, 3, 5]:
        cm = A[A["pos"] % h == 0].groupby("coin")[f"f{h}"].mean()
        G = A[(A["pos"] % h == 0) & A["inreg"]].dropna(subset=[f"f{h}", "drop1", "depth", "r3d", "clv"]).copy()
        G["ex"] = G[f"f{h}"] - G["coin"].map(cm)
        for v in ["drop1", "r3d", "depth", "clv"]:
            sl = stats.linregress(-G[v] if v != "clv" else -G[v], G["ex"])
            res.append({"h": h, "var": v, "n": len(G), "slope_on_neg": sl.slope, "t": sl.slope / sl.stderr})
    out["graded"] = pd.DataFrame(res)
    R = A[A["inreg"]].dropna(subset=["f1", "drop1", "depth"]).copy()
    R["qd"] = pd.qcut(R["drop1"], 5, labels=False)
    out["drop1_quint_by_window"] = R.groupby(["win", "qd"])["f1"].mean().unstack() * 1e4
    out["drop1_quint_by_coin"] = R.groupby(["coin", "qd"])["f1"].mean().unstack() * 1e4
    R["qdep"] = pd.qcut(R["depth"], 3, labels=False)
    R["down"] = (R["drop1"] < 0).astype(int)
    out["depth_x_down_next1"] = R.groupby(["qdep", "down"]).agg(n=("f1", "size"), m=("f1", lambda x: x.mean()*1e4),
        t=("f1", lambda x: stats.ttest_1samp(x, 0).statistic), gain=("gain", "sum"))
    cm3 = A[A["pos"] % 3 == 0].groupby("coin")["f3"].mean()
    G3 = A[(A["pos"] % 3 == 0) & A["inreg"]].dropna(subset=["f3", "drop1"]).copy()
    G3["ex"] = G3["f3"] - G3["coin"].map(cm3)
    G3["qd"] = pd.qcut(G3["drop1"], 3, labels=False)
    out["drop1_terc_f3"] = G3.groupby("qd").agg(n=("ex", "size"), d=("drop1", "mean"), ex=("ex", "mean"),
        t=("ex", lambda x: stats.ttest_1samp(x, 0).statistic))
    return out
