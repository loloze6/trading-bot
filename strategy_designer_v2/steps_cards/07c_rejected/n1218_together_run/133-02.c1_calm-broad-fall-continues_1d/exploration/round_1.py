def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    H = [1, 3, 5, 10]
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            n = len(b)
            r3 = c / c.shift(3) - 1
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            O3 = O / O.shift(3) - 1
            valid = O3.notna().sum(axis=1)
            share = (O3 < 0).sum(axis=1) / valid.replace(0, np.nan)
            mret = O3.mean(axis=1)
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(n), "r3": r3, "share": share,
                              "mkt3": mret, "agit": b["regime_agitation"].values,
                              "trend": b["regime_trend"].values,
                              "year": pd.to_datetime(b["timestamp"]).dt.year.values})
            for h in H:
                d[f"f{h}"] = c.shift(-h) / c - 1
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    # drift per coin per horizon on grid
    out = {}
    for h in H:
        g = D[D["pos"] % h == 0]
        drift = g.groupby("coin")[f"f{h}"].mean()
        D[f"u{h}"] = D[f"f{h}"] - D["coin"].map(drift)
    def summ(sub, h):
        s = sub[sub["pos"] % h == 0][f"u{h}"].dropna()
        if len(s) < 5:
            return pd.Series({"n": len(s), "mean%": np.nan, "t": np.nan})
        return pd.Series({"n": len(s), "mean%": 100 * s.mean(), "t": s.mean() / (s.std(ddof=1) / np.sqrt(len(s)))})
    D = D.dropna(subset=["r3", "share"])
    D["sit"] = np.where(D["r3"] < 0, np.where(D["share"] > 0.5, "fall_broad", "fall_lone"),
                        np.where(D["share"] < 0.5, "rise_broad", "rise_lone"))
    res = []
    for ag in ["calm", "agitated", "all"]:
        sub = D if ag == "all" else D[D["agit"] == ag]
        for s in ["fall_broad", "fall_lone", "rise_broad", "rise_lone"]:
            for h in H:
                x = summ(sub[sub["sit"] == s], h)
                res.append({"agit": ag, "sit": s, "h": h, **x.to_dict()})
    out["unusual move (long-signed) by situation"] = pd.DataFrame(res)
    # calm broad fall: by share bins, 5d
    cb = D[(D["agit"] == "calm") & (D["r3"] < 0)]
    cb = cb.assign(bin=pd.cut(cb["share"], [0, 0.25, 0.5, 0.75, 0.9, 1.0001]))
    out["calm falls by share, 5d"] = cb[cb["pos"] % 5 == 0].groupby("bin")["u5"].agg(["count", "mean"])
    # idiosyncratic: coin r3 minus market r3, broad fall calm, by year/coin
    cbf = D[(D["agit"] == "calm") & (D["sit"] == "fall_broad") & (D["pos"] % 5 == 0)]
    out["calm broad fall 5d by coin"] = cbf.groupby("coin")["u5"].agg(["count", "mean"])
    out["calm broad fall 5d by year"] = cbf.groupby("year")["u5"].agg(["count", "mean"])
    out["calm broad fall 5d by trend"] = cbf.groupby("trend")["u5"].agg(["count", "mean"])
    # relative move: coin minus others' mean, all fall/rise, idiosyncratic size quantiles
    D["rel3"] = D["r3"] - D["mkt3"]
    g5 = D[D["pos"] % 5 == 0].dropna(subset=["rel3", "u5"])
    g5 = g5.assign(q=pd.qcut(g5["rel3"], 5, labels=False))
    out["5d unusual by rel3 quintile x agit"] = g5.groupby(["agit", "q"])["u5"].agg(["count", "mean"]).unstack(0)
    g5m = g5.assign(mq=pd.qcut(g5["mkt3"], 5, labels=False))
    out["5d unusual by market 3d return quintile x agit"] = g5m.groupby(["agit", "mq"])["u5"].agg(["count", "mean"]).unstack(0)
    return out
