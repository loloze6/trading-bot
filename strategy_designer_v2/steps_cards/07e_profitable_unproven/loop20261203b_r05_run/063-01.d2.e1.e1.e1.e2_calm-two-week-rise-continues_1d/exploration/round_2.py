def explore(data):
    import numpy as np, pandas as pd
    out = {}
    bars = data["bars"]
    rows = []
    for coin in bars:
        for w, b in bars[coin].items():
            b = b.copy().reset_index(drop=True)
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "calm")
            r = b["close"].pct_change()
            sd20 = r.rolling(20).std()
            b["z10"] = (b["close"] / b["close"].shift(10) - 1) / (sd20 * np.sqrt(10))
            b["z1"] = r / sd20
            b["z20"] = (b["close"] / b["close"].shift(20) - 1) / (sd20 * np.sqrt(20))
            b["z5"] = (b["close"] / b["close"].shift(5) - 1) / (sd20 * np.sqrt(5))
            b["coin"] = coin; b["w"] = w; b["i"] = np.arange(len(b))
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            for h in [5, 10]:
                b[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    drift = {h: B[B["i"] % h == 0].groupby("coin")[f"f{h}"].mean() for h in [5, 10]}
    sdh = {h: B[B["i"] % h == 0].groupby("coin")[f"f{h}"].std() for h in [5, 10]}
    R = B[B["inreg"]].copy()

    def tday(g, col="ex"):
        dd = g.groupby(["w", "timestamp"])[col].sum()
        return dd.mean() / (dd.std() / np.sqrt(len(dd))) if len(dd) > 2 else np.nan

    for sig in ["z1", "z5", "z10", "z20"]:
        res = []
        for h in [5, 10]:
            g = R[(R["i"] % h == 0)].dropna(subset=[f"f{h}", sig]).copy()
            g["ex"] = g[f"f{h}"] - g["coin"].map(drift[h])
            g["str"] = g["ex"] / g["coin"].map(sdh[h])
            g["q"] = pd.qcut(g[sig], 4, labels=["q1", "q2", "q3", "q4"])
            for q, gg in g.groupby("q", observed=True):
                res.append({"h": h, "q": q, "n": len(gg), "sig_mean": gg[sig].mean(),
                            "ex_%": gg["ex"].mean() * 100, "tot_%": gg[f"f{h}"].mean() * 100,
                            "strength": gg["str"].mean(), "t_day": tday(gg)})
            # rank correlation and slope t (day-clustered approx)
            res.append({"h": h, "q": "spearman", "n": len(g),
                        "sig_mean": g[sig].corr(g["ex"], method="spearman")})
        out[f"quartiles_{sig}"] = pd.DataFrame(res)
    # z10 top quartile vs rest at 5 and 10 by year and by coin
    g = R[(R["i"] % 5 == 0)].dropna(subset=["f5", "z10"]).copy()
    g["ex"] = g["f5"] - g["coin"].map(drift[5])
    thr = g["z10"].quantile(0.75)
    g["top"] = g["z10"] >= thr
    out["z10_top_by_year"] = g.groupby(["year", "top"])["ex"].agg(["size", "mean"]).unstack()
    out["z10_top_by_coin"] = g.groupby(["coin", "top"])["ex"].agg(["size", "mean"]).unstack()
    # all-bars (not grid) check excluding 2020
    g2 = g[g["year"] != 2020]
    out["z10_top_ex2020"] = pd.Series({"n_top": int(g2.top.sum()), "ex_top_%": g2[g2.top]["ex"].mean()*100,
                                       "t_top": tday(g2[g2.top]), "ex_rest_%": g2[~g2.top]["ex"].mean()*100})
    # same in other regimes (out of rising calm) for z10 top quartile at 5d
    O = B[(~B["inreg"]) & (B["i"] % 5 == 0)].dropna(subset=["f5", "z10"]).copy()
    O["ex"] = O["f5"] - O["coin"].map(drift[5])
    O["reg"] = O["regime_trend"] + "_" + O["regime_agitation"]
    O["q"] = pd.qcut(O["z10"], 4, labels=["q1", "q2", "q3", "q4"])
    out["outside_regime_z10_quartiles"] = O.groupby("q", observed=True)["ex"].agg(["size", "mean"])
    return out
