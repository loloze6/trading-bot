def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r3 = c / c.shift(3) - 1
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            o3 = O / O.shift(3) - 1
            valid = o3.notna().sum(axis=1)
            share = (o3 > 0).sum(axis=1) / valid.replace(0, np.nan)
            f = b["forecast"].astype(float).fillna(0)
            # step-5 style case: forecast magnitude rising >=2 above its lowest since last bet, reset when flat
            mag = (-f).clip(lower=0).values
            case = np.zeros(len(b), bool); low = 0.0
            for i in range(len(b)):
                if mag[i] == 0: low = 0.0; continue
                if mag[i] - low >= 2: case[i] = True; low = mag[i]
                else: low = min(low, mag[i])
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D"),
                              "r3": r3, "share": share, "nvalid": valid,
                              "omean": o3.mean(axis=1), "fc": f, "case": case,
                              "trend": b["regime_trend"], "agit": b["regime_agitation"],
                              "f5": c.shift(-5) / c - 1})
            d["cell"] = d["pos"] // 5
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    dr = D[D["pos"] % 5 == 0].groupby("coin")["f5"].mean()
    D["u5"] = D["f5"] - D["coin"].map(dr)
    def ct(g, col="u5", sign=1):
        g = g.dropna(subset=[col])
        if len(g) < 5: return pd.Series({"n": len(g)})
        x = sign * g[col]
        s = (x - x.mean()).groupby(g["day"]).sum()
        G = len(s); se = np.sqrt((s**2).sum() * G / (G - 1)) / len(x)
        return pd.Series({"n": len(x), "days": G, "mean": x.mean(), "t_clu": x.mean() / se})
    out = {}
    # replicated step-5 cases: first case per grid cell
    Cs = D[D["case"]].groupby(["coin", "win", "cell"]).head(1)
    out["step5_cases_short_dir"] = ct(Cs, sign=-1).to_frame("v")
    Cs = Cs.copy()
    Cs["nv"] = pd.cut(Cs["nvalid"], [0, 2, 5, 8, 11])
    out["step5_by_nvalid"] = Cs.groupby("nv").apply(lambda g: ct(g, sign=-1)).unstack() if False else Cs.groupby("nv")["u5"].agg(["count", "mean"])
    out["step5_by_share"] = Cs.groupby(pd.cut(Cs["share"], [0.5, 0.75, 0.9, 1.0]))["u5"].agg(["count", "mean"])
    out["step5_by_agit"] = Cs.groupby("agit")["u5"].agg(["count", "mean"])
    out["step5_by_year"] = Cs.groupby("year")["u5"].agg(["count", "mean"])
    out["step5_by_coin"] = Cs.groupby("coin")["u5"].agg(["count", "mean"])
    out["step5_by_fcmag"] = Cs.groupby(pd.qcut(-Cs["fc"], 3, duplicates="drop"))["u5"].agg(["count", "mean"])
    # grid version, choppy coin-up, graded by share, clustered t, nvalid>=5
    G = D[(D["pos"] % 5 == 0) & (D["trend"] == "choppy") & (D["r3"] > 0) & (D["nvalid"] >= 5)].copy()
    G["sb"] = pd.cut(G["share"], [-0.01, 0.5, 0.75, 0.9, 1.0])
    out["grid_choppy_up_share_nv5"] = G.groupby("sb").apply(lambda g: ct(g))
    out["grid_choppy_up_share_nv5_agit"] = G[G["share"] > 0.75].groupby("agit").apply(lambda g: ct(g))
    out["grid_choppy_up_share_gt075_year"] = G[G["share"] > 0.75].groupby("year")["u5"].agg(["count", "mean"])
    # mirror: choppy coin down, share of others down
    Dn = D[(D["pos"] % 5 == 0) & (D["trend"] == "choppy") & (D["r3"] < 0) & (D["nvalid"] >= 5)].copy()
    Dn["sb"] = pd.cut(1 - Dn["share"], [-0.01, 0.5, 0.75, 0.9, 1.0])
    out["grid_choppy_down_sharedown_nv5"] = Dn.groupby("sb").apply(lambda g: ct(g))
    # correlation of share with u5 in choppy coin-up (all nvalid>=3)
    H = D[(D["pos"] % 5 == 0) & (D["trend"] == "choppy") & (D["r3"] > 0) & (D["nvalid"] >= 3)].dropna(subset=["u5", "share"])
    out["spearman_share_u5_choppy_up"] = pd.Series(stats.spearmanr(H["share"], H["u5"])[:2], index=["rho", "p"])
    out["n_case_bars_all"] = int(D["case"].sum())
    return out
