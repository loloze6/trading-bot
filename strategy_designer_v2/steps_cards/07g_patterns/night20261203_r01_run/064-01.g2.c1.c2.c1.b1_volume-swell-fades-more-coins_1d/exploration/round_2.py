def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    feats_all = {}
    for H in (3, 5):
        rows, allret = [], []
        for coin, ws in data["bars"].items():
            for w, b in ws.items():
                b = b.reset_index(drop=True)
                s = b["close"].astype(float)
                c = s.values
                n = len(b)
                r1 = s.pct_change()
                vol20 = r1.rolling(20).std()
                vs = b["volume"].astype(float)
                rng = (b["high"] - b["low"]) / s.shift(1)
                upwick = (b["high"] - np.maximum(b["open"], b["close"])) / (b["high"] - b["low"])
                clpos = (b["close"] - b["low"]) / (b["high"] - b["low"])
                feat = pd.DataFrame({
                    "r1z": r1 / vol20,
                    "r3z": (s / s.shift(3) - 1) / (vol20 * np.sqrt(3)),
                    "r10z": (s / s.shift(10) - 1) / (vol20 * np.sqrt(10)),
                    "rngz": rng / vol20,
                    "upwick": upwick,
                    "clpos": clpos,
                    "vspike": vs / vs.shift(1).rolling(20).mean(),
                    "vup": (vs * np.sign(r1)).rolling(5).sum() / vs.rolling(5).sum(),
                    "dist_hi20": s / s.rolling(20).max() - 1,
                    "updays10": (r1 > 0).rolling(10).sum(),
                })
                for i in range(0, n - H, H):
                    f = c[i + H] / c[i] - 1
                    allret.append((coin, f))
                    if b.loc[i, "regime_trend"] == "rising" and b.loc[i, "regime_agitation"] == "agitated":
                        row = feat.iloc[i].to_dict()
                        row.update(coin=coin, w=w, f=f, wd=pd.Timestamp(b.loc[i, "timestamp"]).weekday())
                        rows.append(row)
        d = pd.DataFrame(rows)
        a = pd.DataFrame(allret, columns=["coin", "f"])
        d["ex"] = d["f"] - d["coin"].map(a.groupby("coin")["f"].mean())
        d["sd"] = d["coin"].map(a.groupby("coin")["f"].std())
        d["str"] = d["ex"] / d["sd"]
        res = []
        for ft in ["r1z", "r3z", "r10z", "rngz", "upwick", "clpos", "vspike", "vup", "dist_hi20", "updays10"]:
            x = d[[ft, "str"]].replace([np.inf, -np.inf], np.nan).dropna()
            if len(x) < 30: continue
            rho, p = stats.spearmanr(x[ft], x["str"])
            q = pd.qcut(x[ft].rank(method="first"), 3, labels=False)
            lo, hi = x["str"][q == 0], x["str"][q == 2]
            t = stats.ttest_ind(hi, lo, equal_var=False).statistic
            res.append(dict(feat=ft, n=len(x), rho=round(rho, 3), p=round(p, 3),
                            lowT=round(lo.mean(), 3), highT=round(hi.mean(), 3), t_hi_lo=round(t, 2)))
        out[f"H{H} n cases"] = len(d)
        out[f"H{H} mean str, t"] = f"{d['str'].mean():.3f}, t {stats.ttest_1samp(d['str'], 0).statistic:.2f}"
        out[f"H{H} feature terciles (strength)"] = pd.DataFrame(res)
        out[f"H{H} by weekday"] = d.groupby("wd")["str"].agg(["count", "mean"]).round(3)
    # book in regime: largest loss/gain days context
    recs = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.reset_index(drop=True)
            s = b["close"].astype(float)
            r1 = s.pct_change()
            nxt = s.shift(-1) / s - 1
            m = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            pos = b["postRebalance_current_allocation"].astype(float)
            g = pos * nxt
            recs.append(pd.DataFrame({"coin": coin, "g": g[m], "pos": pos[m], "nxt": nxt[m], "r1z": (r1 / r1.rolling(20).std())[m]}))
    R = pd.concat(recs).dropna()
    out["book coin-days in regime"] = len(R)
    out["share short / long"] = f"{(R['pos']<0).mean():.3f} / {(R['pos']>0).mean():.3f}"
    out["gain on short days, long days (bps)"] = f"{R.loc[R.pos<0,'g'].mean()*1e4:.2f}, {R.loc[R.pos>0,'g'].mean()*1e4:.2f}"
    q = pd.qcut(R["r1z"].rank(method="first"), 5, labels=False)
    out["next-day coin return by today's r1z quintile (bps)"] = (R.groupby(q)["nxt"].agg(["count", "mean"]) * [1, 1e4]).round(2)
    return out
