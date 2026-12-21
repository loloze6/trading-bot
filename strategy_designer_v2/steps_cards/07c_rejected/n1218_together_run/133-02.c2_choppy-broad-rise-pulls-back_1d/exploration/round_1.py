def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [1, 3, 5, 10]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r3 = c / c.shift(3) - 1
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            o3 = O / O.shift(3) - 1
            valid = o3.notna().sum(axis=1)
            up = (o3 > 0).sum(axis=1)
            share = up / valid.replace(0, np.nan)
            o_mean = o3.mean(axis=1)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "r3": r3, "share": share, "nvalid": valid, "omean": o_mean,
                              "trend": b["regime_trend"], "agit": b["regime_agitation"]})
            for h in H:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D[D["nvalid"] >= 3]
    # drift per coin per horizon from non-overlapping grid over all windows
    out = {}
    for h in H:
        g = D[D["pos"] % h == 0]
        dr = g.groupby("coin")[f"f{h}"].mean()
        D[f"u{h}"] = D[f"f{h}"] - D["coin"].map(dr)
    D["broad"] = np.where(D["share"] > 0.5, "broad", "lone")
    D["dir"] = np.where(D["r3"] > 0, "up", "down")
    def summ(G, h):
        g = G[(G["pos"] % h == 0)].dropna(subset=[f"u{h}"])
        if len(g) < 5: return pd.Series({"n": len(g)})
        m = g[f"u{h}"].mean()
        t = stats.ttest_1samp(g[f"u{h}"], 0).statistic
        return pd.Series({"n": len(g), "mean_unusual": m, "t": t})
    res = []
    for tr in ["choppy", "all"]:
        S = D if tr == "all" else D[D["trend"] == "choppy"]
        for (bd, dr_), G in S.groupby(["broad", "dir"]):
            for h in H:
                s = summ(G, h); s["trend"] = tr; s["grp"] = bd + "_" + dr_; s["h"] = h
                res.append(s)
    out["groups_raw_unusual"] = pd.DataFrame(res)
    # grading in choppy, coin up: share buckets, 5d
    C = D[(D["trend"] == "choppy") & (D["r3"] > 0)].copy()
    C["sb"] = pd.cut(C["share"], [-0.01, 0.25, 0.5, 0.75, 0.9, 1.0])
    out["choppy_up_by_share_5d"] = C[C["pos"] % 5 == 0].groupby("sb")["u5"].agg(["count", "mean", "std"])
    out["choppy_up_by_share_1d"] = C.groupby("sb")["u1"].agg(["count", "mean"])
    # by regime trend, broad up, 5d
    B = D[(D["r3"] > 0) & (D["share"] > 0.5) & (D["pos"] % 5 == 0)]
    out["broadup_by_trend_5d"] = B.groupby(["trend", "agit"])["u5"].agg(["count", "mean"])
    # relative move: coin r3 minus others mean, forward unusual 5d, choppy & all
    for tr in ["choppy", "all"]:
        S = D if tr == "all" else D[D["trend"] == "choppy"]
        S = S[S["pos"] % 5 == 0].dropna(subset=["u5", "r3", "omean"]).copy()
        S["rel"] = S["r3"] - S["omean"]
        S["q"] = pd.qcut(S["rel"], 5, labels=False)
        out[f"rel_quintile_5d_{tr}"] = S.groupby("q")["u5"].agg(["count", "mean"])
        S["mq"] = pd.qcut(S["omean"], 5, labels=False)
        out[f"market3d_quintile_5d_{tr}"] = S.groupby("mq")["u5"].agg(["count", "mean"])
    # by coin, choppy broad up 5d
    out["choppy_broadup_by_coin_5d"] = D[(D["trend"] == "choppy") & (D["r3"] > 0) & (D["share"] > 0.5) & (D["pos"] % 5 == 0)].groupby("coin")["u5"].agg(["count", "mean"])
    return out
