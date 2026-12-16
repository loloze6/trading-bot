def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    H = [5, 10, 20]
    rows = []
    drift = {h: {} for h in H}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            c = b["close"].values
            for h in H:
                idx = np.arange(0, len(c) - h, h)
                allr[h] += list(c[idx + h] / c[idx] - 1)
        for h in H:
            drift[h][coin] = np.mean(allr[h]) if allr[h] else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; lo = b["low"]; hi = b["high"]
            f = pd.DataFrame({
                "r1": c.pct_change(),
                "r5": c.pct_change(5),
                "r20": c.pct_change(20),
                "dlow": c / lo.shift(1).rolling(20).min() - 1,
                "dhigh": c / hi.shift(1).rolling(20).max() - 1,
                "vol20": c.pct_change().rolling(20).std(),
                "pos20": (c - lo.rolling(20).min()) / (hi.rolling(20).max() - lo.rolling(20).min()),
                "volr": b["volume"] / b["volume"].shift(1).rolling(20).mean(),
                "clv": (c - lo) / (hi - lo),
            })
            f["r1s"] = f["r1"] / f["vol20"]
            f["r5s"] = f["r5"] / (f["vol20"] * np.sqrt(5))
            f["r20s"] = f["r20"] / (f["vol20"] * np.sqrt(20))
            f["rc"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            f["coin"] = coin; f["win"] = w; f["pos"] = np.arange(len(b))
            f["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            for h in H:
                f[f"u{h}"] = c.shift(-h) / c - 1 - drift[h][coin]
            rows.append(f)
    F = pd.concat(rows, ignore_index=True)
    R = F[F["rc"]]
    out["rc bars per coin"] = R.groupby("coin").size()
    res = []
    for h in H:
        G = R[(R["pos"] % h == 0)].dropna(subset=[f"u{h}"])
        for feat in ["r1s", "r5s", "r20s", "dlow", "dhigh", "vol20", "pos20", "volr", "clv"]:
            g = G.dropna(subset=[feat])
            if len(g) < 50: continue
            q = pd.qcut(g[feat].rank(method="first"), 5, labels=False)
            m = g.groupby(q)[f"u{h}"].agg(["mean", "count"])
            lo_ = g[q == 0][f"u{h}"]; hi_ = g[q == 4][f"u{h}"]
            t = stats.ttest_ind(hi_, lo_, equal_var=False).statistic
            rho = stats.spearmanr(g[feat], g[f"u{h}"]).correlation
            res.append({"h": h, "feat": feat, "q1": m["mean"].iloc[0], "q3": m["mean"].iloc[2],
                        "q5": m["mean"].iloc[4], "n": len(g), "t_q5-q1": t, "spearman": rho})
    out["quintiles unusual move rc"] = pd.DataFrame(res).round(4)
    for h in [5, 20]:
        G = R[(R["pos"] % h == 0)].dropna(subset=[f"u{h}"])
        out[f"rc mean u{h}"] = pd.Series({"mean": G[f"u{h}"].mean(), "t": stats.ttest_1samp(G[f"u{h}"], 0).statistic, "n": len(G)})
        out[f"rc u{h} by weekday"] = G.groupby("wd")[f"u{h}"].agg(["mean", "count"]).round(4)
    # book trades
    T = pd.concat([t.assign(coin=c) for c, ws in data["trades"].items() for t in ws.values() if len(t)], ignore_index=True)
    out["trades"] = T.groupby("coin")["net_profit_loss_percent"].agg(["mean", "count", "median"]).round(3)
    return out
