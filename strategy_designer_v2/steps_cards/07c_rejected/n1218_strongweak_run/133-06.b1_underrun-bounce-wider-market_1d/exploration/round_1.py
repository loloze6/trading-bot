def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [col for col in b.columns if col.startswith("other_close_")]
            O = b[oc].astype(float)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                               "year": pd.to_datetime(b["timestamp"]).dt.year,
                               "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            for L in [1, 3, 7, 20]:
                cr = np.log(c / c.shift(L))
                orr = np.log(O / O.shift(L)).mean(axis=1)
                df[f"gap{L}"] = cr - orr
            for h in [1, 2, 5, 10]:
                df[f"f{h}"] = c.shift(-h) / c - 1
                ofw = (O.shift(-h) / O - 1).mean(axis=1)
                df[f"rel{h}"] = df[f"f{h}"] - ofw
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    # drift per coin per h over grid
    res = []
    for h in [1, 2, 5, 10]:
        G = D[D["pos"] % h == 0].copy()
        drift = G.groupby("coin")[f"f{h}"].transform("mean")
        G["ex"] = G[f"f{h}"] - drift
        for L in [1, 3, 7, 20]:
            g = G.dropna(subset=[f"gap{L}", "ex", f"rel{h}"])
            r, p = stats.spearmanr(g[f"gap{L}"], g["ex"])
            r2, _ = stats.spearmanr(g[f"gap{L}"], g[f"rel{h}"])
            q = pd.qcut(g[f"gap{L}"], 5, labels=False)
            m = g.groupby(q)["ex"].mean()
            res.append({"L": L, "h": h, "n": len(g), "rho_ex": r, "t_rho": r*np.sqrt(len(g)), "rho_rel": r2,
                        "q1_ex%": 100*m.iloc[0], "q3_ex%": 100*m.iloc[2], "q5_ex%": 100*m.iloc[-1]})
    out["gap_vs_forward"] = pd.DataFrame(res).round(4)
    # 1-day lag, 2-day horizon, by regime / year / coin
    h = 2
    G = D[D["pos"] % h == 0].copy()
    G["ex"] = G["f2"] - G.groupby("coin")["f2"].transform("mean")
    G = G.dropna(subset=["gap1", "ex"])
    G["neg"] = G["gap1"] < 0
    def summ(x):
        n = x[x["neg"]]; p = x[~x["neg"]]
        r = stats.spearmanr(x["gap1"], x["ex"])[0] if len(x) > 10 else np.nan
        return pd.Series({"n": len(x), "rho": r, "lag_ex%": 100*n["ex"].mean(), "lead_ex%": 100*p["ex"].mean(),
                          "lag_t": stats.ttest_1samp(n["ex"], 0)[0] if len(n) > 2 else np.nan})
    out["by_regime"] = G.groupby(["trend", "agit"]).apply(summ).round(3)
    out["by_year"] = G.groupby("year").apply(summ).round(3)
    out["by_coin"] = G.groupby("coin").apply(summ).round(3)
    return out
