def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r3 = c / c.shift(3) - 1
            oc = [k for k in range(1, 12) if f"other_close_{k}" in b.columns]
            O = pd.DataFrame({k: b[f"other_close_{k}"].astype(float) for k in oc})
            Or3 = O / O.shift(3) - 1
            nvalid = Or3.notna().sum(axis=1)
            down = (Or3 < 0).sum(axis=1) / nvalid.replace(0, np.nan)
            omean = Or3.mean(axis=1)
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "r3": r3, "down": down, "omean": omean, "nvalid": nvalid,
                              "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            for h in (1, 3, 5, 10):
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D[D["nvalid"] >= 3]
    out = {}
    def summ(g, col):
        x = g[col].dropna()
        n = len(x)
        if n < 3: return pd.Series({"n": n, "mean%": np.nan, "t": np.nan})
        return pd.Series({"n": n, "mean%": 100 * x.mean(), "t": x.mean() / (x.std() / np.sqrt(n))})
    # grid h=3 and drift
    G = D[D["pos"] % 3 == 0].copy()
    drift = G.groupby("coin")["f3"].mean()
    G["u3"] = G["f3"] - G["coin"].map(drift)
    G["side"] = np.where(G["r3"] < 0, "fell", "rose")
    G["share_with"] = np.where(G["r3"] < 0, G["down"], 1 - G["down"])
    G["breadth"] = pd.cut(G["share_with"], [-0.01, 0.34, 0.5, 0.67, 1.01], labels=["alone<=1/3", "1/3-1/2", "1/2-2/3", "broad>2/3"])
    out["u3 (raw, not signed) by trend x side x breadth"] = G.groupby(["trend", "side", "breadth"]).apply(summ, "u3").round(3)
    out["u3 all regimes by side x breadth"] = G.groupby(["side", "breadth"]).apply(summ, "u3").round(3)
    # relative move: coin r3 minus others' mean
    G["rel"] = G["r3"] - G["omean"]
    G["relq"] = pd.qcut(G["rel"], 5, labels=False)
    out["u3 by quintile of coin r3 minus others r3, trend"] = G.groupby(["trend", "relq"]).apply(summ, "u3").round(3)
    # horizons for lone falls in choppy, per-horizon grid
    res = {}
    for h in (1, 3, 5, 10):
        Gh = D[D["pos"] % h == 0].copy()
        dr = Gh.groupby("coin")[f"f{h}"].mean()
        Gh["u"] = Gh[f"f{h}"] - Gh["coin"].map(dr)
        for nm, m in {"lonefall_choppy": (Gh.r3 < 0) & (Gh.down <= .5) & (Gh.trend == "choppy"),
                      "lonefall_all": (Gh.r3 < 0) & (Gh.down <= .5),
                      "broadfall_choppy": (Gh.r3 < 0) & (Gh.down > .5) & (Gh.trend == "choppy"),
                      "lonerise_choppy": (Gh.r3 > 0) & (Gh.down >= .5) & (Gh.trend == "choppy"),
                      "broadrise_choppy": (Gh.r3 > 0) & (Gh.down < .5) & (Gh.trend == "choppy")}.items():
            s = summ(Gh[m], "u"); res[(nm, h)] = s
    out["horizons"] = pd.DataFrame(res).T.round(3)
    # grading inside lone falls choppy: corr of r3 and rel with u3
    L = G[(G.r3 < 0) & (G.down <= .5) & (G.trend == "choppy")].dropna(subset=["u3"])
    out["lonefall choppy: spearman u3 vs r3, vs down, vs rel"] = str([round(stats.spearmanr(L[c], L["u3"])[0], 3) for c in ("r3", "down", "rel")]) + f" n={len(L)}"
    L["r3q"] = pd.qcut(L["r3"], 3, labels=["deep", "mid", "shallow"])
    out["lonefall choppy by depth"] = L.groupby("r3q").apply(summ, "u3").round(3)
    out["lonefall choppy by agitation"] = L.groupby("agit").apply(summ, "u3").round(3)
    out["lonefall choppy by year"] = L.groupby("year").apply(summ, "u3").round(3)
    out["lonefall choppy by coin"] = L.groupby("coin").apply(summ, "u3").round(3)
    return out
