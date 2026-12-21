def explore(data):
    import pandas as pd, numpy as np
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
            avail = o3.notna().sum(axis=1)
            down = (o3 < 0).sum(axis=1)
            share = down / avail.replace(0, np.nan)
            omean = o3.mean(axis=1)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)),
                              "r3": r3, "share": share, "omean": omean,
                              "ag": b["regime_agitation"], "tr": b["regime_trend"],
                              "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D")})
            for h in H:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin per horizon on grid
    for h in H:
        g = D[D["pos"] % h == 0]
        m = g.groupby("coin")[f"f{h}"].mean()
        D[f"x{h}"] = D[f"f{h}"] - D["coin"].map(m)
    def tstat(s, days):
        s = pd.Series(s.values, index=days.values).dropna()
        if len(s) < 5: return np.nan
        agg = s.groupby(level=0).sum()
        G = len(agg); n = len(s)
        m = s.mean()
        se = np.sqrt((agg - agg.index.map(lambda x: 0)).pow(2).sum()) if False else None
        dev = (s - m).groupby(level=0).sum()
        se = np.sqrt((dev**2).sum() * G / (G - 1)) / n
        return m / se
    def summ(mask, h, name_rows):
        g = D[mask & (D["pos"] % h == 0)].dropna(subset=[f"x{h}"])
        return {"n": len(g), "days": g["day"].nunique(),
                "mean_x%": 100 * g[f"x{h}"].mean(), "t": tstat(g[f"x{h}"], g["day"])}
    out = {}
    # 1. fall/rise x broad/lone x calm/all, for horizons
    res = []
    for ag in ["calm", "agitated", "all"]:
        agm = (D["ag"] == ag) if ag != "all" else D["ag"].notna()
        for side in ["fall", "rise"]:
            sm = D["r3"] < 0 if side == "fall" else D["r3"] > 0
            for grp, gm in [("broad", (D["share"] > 0.5) if side == "fall" else (D["share"] < 0.5)),
                            ("lone", (D["share"] < 0.5) if side == "fall" else (D["share"] > 0.5))]:
                for h in H:
                    s = summ(agm & sm & gm, h, None)
                    res.append({"ag": ag, "side": side, "grp": grp, "h": h, **s})
    out["unsigned_excess_by_cell"] = pd.DataFrame(res).round(3)
    # 2. calm falls: by share bucket, 5d
    m = (D["ag"] == "calm") & (D["r3"] < 0)
    g = D[m & (D["pos"] % 5 == 0)].dropna(subset=["x5", "share"])
    g["sb"] = pd.cut(g["share"], [-0.01, 0.25, 0.5, 0.75, 0.9, 1.0])
    out["calm_fall_by_share_x5"] = g.groupby("sb", observed=True)["x5"].agg(["count", "mean"]).assign(mean=lambda x: 100*x["mean"]).round(3)
    # by own fall size within broad calm falls
    gb = g[g["share"] > 0.5].copy()
    gb["r3q"] = pd.qcut(gb["r3"], 4, labels=False)
    out["calm_broadfall_by_ownfall_q_x5"] = gb.groupby("r3q")["x5"].agg(["count", "mean"]).assign(mean=lambda x: 100*x["mean"]).round(3)
    # relative move: own r3 minus others mean, calm, all bars
    a = D[(D["ag"] == "calm") & (D["pos"] % 5 == 0)].dropna(subset=["x5", "r3", "omean"]).copy()
    a["rel"] = a["r3"] - a["omean"]
    a["relq"] = pd.qcut(a["rel"], 5, labels=False)
    out["calm_by_rel3_quintile_x5"] = a.groupby("relq")[["rel", "x5"]].mean().mul(100).round(3)
    a["omq"] = pd.qcut(a["omean"], 5, labels=False)
    out["calm_by_others_mean3_quintile_x5"] = a.groupby("omq")[["omean", "x5"]].mean().mul(100).round(3)
    out["calm_broadfall_by_year_x5"] = gb.groupby("year")["x5"].agg(["count", "mean"]).assign(mean=lambda x: 100*x["mean"]).round(3)
    out["calm_broadfall_by_coin_x5"] = gb.groupby("coin")["x5"].agg(["count", "mean"]).assign(mean=lambda x: 100*x["mean"]).round(3)
    out["calm_broadfall_by_trend_x5"] = gb.groupby("tr")["x5"].agg(["count", "mean"]).assign(mean=lambda x: 100*x["mean"]).round(3)
    return out
