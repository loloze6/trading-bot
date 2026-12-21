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
            down_all11 = (Or3 < 0).sum(axis=1) / 11.0
            omean = Or3.mean(axis=1)
            d = pd.DataFrame({"coin": coin, "w": w, "pos": np.arange(len(b)),
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "r3": r3, "down": down, "down11": down_all11, "omean": omean, "nvalid": nvalid,
                              "fc": b["forecast"].astype(float),
                              "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            for h in (1, 3, 5):
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    out = {}
    def dct(g, col):
        g = g.dropna(subset=[col])
        n = len(g)
        if n < 3: return pd.Series({"n": n, "days": np.nan, "mean%": np.nan, "t_day": np.nan})
        m = g[col].mean()
        s = (g[col] - m).groupby(g["day"]).sum()
        se = np.sqrt((s ** 2).sum()) / n
        return pd.Series({"n": n, "days": g["day"].nunique(), "mean%": 100 * m, "t_day": m / se if se > 0 else np.nan})
    # 1) step-5-like cases: forecast<0 on choppy bars, grid h=3; how many others existed
    G = D[D["pos"] % 3 == 0].copy()
    drift = G.groupby("coin")["f3"].mean()
    G["u3"] = G["f3"] - G["coin"].map(drift)
    A = G[(G.fc < 0) & (G.trend == "choppy")].copy()
    A["others_present"] = pd.cut(A["nvalid"], [-1, 0, 2, 5, 11], labels=["0", "1-2", "3-5", "6-11"])
    A["us"] = -A["u3"]
    out["active short bars (grid3) by others present: signed-short u3"] = A.groupby("others_present").apply(dct, "us").round(3)
    # 2) choppy baseline and rises graded by breadth, all horizons, nvalid>=3
    for h in (1, 3, 5):
        Gh = D[(D["pos"] % h == 0) & (D.nvalid >= 3)].copy()
        dr = Gh.groupby("coin")[f"f{h}"].mean()
        Gh["u"] = Gh[f"f{h}"] - Gh["coin"].map(dr)
        C = Gh[Gh.trend == "choppy"].copy()
        C["grp"] = np.where(C.r3 > 0, np.where(C.down < 0.5, "rise_broad", "rise_lone"),
                            np.where(C.down > 0.5, "fall_broad", "fall_lone"))
        out[f"choppy h{h} by group (baseline last)"] = pd.concat([C.groupby("grp").apply(dct, "u"),
                                                                  dct(C, "u").to_frame("all_choppy").T]).round(3)
    # 3) choppy broad rise grading at h=3
    Gh = D[(D["pos"] % 3 == 0) & (D.nvalid >= 3)].copy()
    dr = Gh.groupby("coin")["f3"].mean(); Gh["u"] = Gh["f3"] - Gh["coin"].map(dr)
    R = Gh[(Gh.trend == "choppy") & (Gh.r3 > 0)].dropna(subset=["u"]).copy()
    R["upshare"] = 1 - R["down"]
    R["upq"] = pd.qcut(R["upshare"].rank(method="first"), 3, labels=["fewest up", "mid", "most up"])
    out["choppy rises h3 by share of others up"] = R.groupby("upq").apply(dct, "u").round(3)
    R["omq"] = pd.qcut(R["omean"], 3, labels=["others small", "mid", "others big"])
    out["choppy rises h3 by others mean 3d return"] = R.groupby("omq").apply(dct, "u").round(3)
    R["r3q"] = pd.qcut(R["r3"], 3, labels=["small", "mid", "big"])
    out["choppy rises h3 by coin r3"] = R.groupby("r3q").apply(dct, "u").round(3)
    out["choppy rises: spearman u vs upshare, omean, r3"] = str([round(stats.spearmanr(R[c], R["u"])[0], 3) for c in ("upshare", "omean", "r3")]) + f" n={len(R)}"
    B = R[R.upshare > 0.5]
    out["choppy broad rise h3 by year"] = B.groupby("year").apply(dct, "u").round(3)
    out["choppy broad rise h3 by coin"] = B.groupby("coin").apply(dct, "u").round(3)
    out["choppy broad rise h3 by agitation"] = B.groupby("agit").apply(dct, "u").round(3)
    # same across other regimes for comparison
    Gh["grp"] = np.where((Gh.r3 > 0) & (Gh.down < .5), "broadrise", "other")
    out["broad rise h3 by trend"] = Gh[Gh.grp == "broadrise"].groupby("trend").apply(dct, "u").round(3)
    return out
