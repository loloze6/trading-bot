def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        allr = {H: [] for H in (1, 3, 5)}
        for w, b in wins.items():
            c = b["close"].values
            for H in (1, 3, 5):
                for i in range(0, len(c) - H, H):
                    allr[H].append(c[i + H] / c[i] - 1)
        drift = {H: np.mean(allr[H]) for H in allr}
        sd = {H: np.std(allr[H], ddof=1) for H in allr}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"]; v = b["volume"]; h = b["high"]; l = b["low"]
            r1 = c.pct_change()
            vol20 = r1.rolling(20).std()
            d = {"coin": coin, "win": w, "pos": np.arange(len(b)), "r1": r1,
                 "r1z": r1 / vol20, "vr": v / v.shift(1).rolling(30).mean(),
                 "hi20": c / h.rolling(20).max() - 1,
                 "hi20z": (c / h.rolling(20).max() - 1) / vol20,
                 "ma20": (c / c.rolling(20).mean() - 1) / vol20,
                 "r3z": (c / c.shift(3) - 1) / (vol20 * np.sqrt(3)),
                 "clv": (c - l) / (h - l).replace(0, np.nan),
                 "wd": pd.to_datetime(b["timestamp"]).dt.weekday,
                 "rc": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")}
            for H in (1, 3, 5):
                d["ex%d" % H] = -(c.shift(-H) / c - 1 - drift[H])
                d["exs%d" % H] = d["ex%d" % H] / sd[H]
            rows.append(pd.DataFrame(d))
    D = pd.concat(rows)
    D = D[D["rc"]]
    out = {}
    def q(col, sub, H, k=5):
        s = sub.dropna(subset=[col, "ex%d" % H])
        s = s.assign(qq=pd.qcut(s[col], k, labels=False, duplicates="drop"))
        g = s.groupby("qq").agg(lo=(col, "min"), hi=(col, "max"), n=("ex%d" % H, "size"),
                                ex=("ex%d" % H, "mean"),
                                t=("ex%d" % H, lambda x: x.mean() / (x.std() / np.sqrt(len(x)))))
        rho = stats.spearmanr(s[col], s["ex%d" % H])
        g.loc["rho"] = [rho.correlation, rho.pvalue, len(s), np.nan, np.nan]
        return g
    # 1-day horizon: every bar is independent
    for col in ["hi20z", "ma20", "r1z", "r3z", "clv", "vr"]:
        out["h1 " + col] = q(col, D, 1)
    out["h1 weekday"] = D.groupby("wd")["ex1"].agg(["size", "mean", lambda x: x.mean() / (x.std() / np.sqrt(len(x)))])
    # 5-day horizon: robustness over the 5 grid offsets
    res = []
    for off in range(5):
        G = D[D["pos"] % 5 == off].dropna(subset=["ex5"])
        for col in ["hi20z", "ma20", "r1z", "r3z"]:
            s = G.dropna(subset=[col])
            rho = stats.spearmanr(s[col], s["ex5"])
            top = s[s[col] >= s[col].quantile(0.8)]["ex5"].mean()
            bot = s[s[col] <= s[col].quantile(0.2)]["ex5"].mean()
            res.append([off, col, len(s), rho.correlation, rho.pvalue, bot, top])
    out["h5 offsets"] = pd.DataFrame(res, columns=["off", "col", "n", "rho", "p", "ex_bottom20", "ex_top20"])
    # 3-day horizon on its grid
    G3 = D[D["pos"] % 3 == 0]
    for col in ["hi20z", "ma20", "r3z"]:
        out["h3 " + col] = q(col, G3, 3)
    return out
