def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        # coin normal drift and usual move over all windows (non-overlapping 5-bar grid)
        allret = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                allret.append(c[i + H] / c[i] - 1)
        drift = np.mean(allret) if allret else np.nan
        usual = np.std(allret, ddof=1) if len(allret) > 2 else np.nan
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = b["high"] - b["low"]
            b["rr"] = rng / rng.rolling(20, min_periods=20).mean()
            b["loc"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["r1"] = b["close"].pct_change()
            b["r5"] = b["close"].pct_change(5)
            b["r20"] = b["close"].pct_change(20)
            b["hi20"] = b["close"] / b["high"].rolling(20).max() - 1
            b["lo20"] = b["close"] / b["low"].rolling(20).min() - 1
            b["vol20"] = b["r1"].rolling(20).std()
            b["vr"] = b["volume"] / b["volume"].rolling(20).mean()
            b["fwd"] = b["close"].shift(-H) / b["close"] - 1
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["yr"] = pd.to_datetime(b["timestamp"]).dt.year
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            g = b.iloc[::H]
            g = g[(g["regime_trend"] == "rising") & (g["regime_agitation"] == "agitated")]
            g = g.dropna(subset=["fwd"])
            g = g.assign(coin=coin, win=w, un=g["fwd"] - drift, usual=usual)
            rows.append(g)
    d = pd.concat(rows)
    out = {"n grid cases in regime": len(d), "mean unusual all": d["un"].mean(),
           "t all": d["un"].mean() / (d["un"].std() / np.sqrt(len(d)))}
    def tab(col, q=4):
        x = d.dropna(subset=[col])
        x = x.assign(b=pd.qcut(x[col], q, labels=False, duplicates="drop"))
        r = x.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), n=("un", "size"),
                               mean=("un", "mean"), sd=("un", "std"))
        r["t"] = r["mean"] / (r["sd"] / np.sqrt(r["n"]))
        return r.drop(columns="sd").round(4)
    for col in ["rr", "loc", "r1", "r5", "r20", "hi20", "lo20", "vol20", "vr"]:
        out["q " + col] = tab(col)
    sp = {}
    for col in ["rr", "loc", "r1", "r5", "r20", "hi20", "lo20", "vol20", "vr"]:
        x = d.dropna(subset=[col])
        rho, p = stats.spearmanr(x[col], x["un"])
        sp[col] = (round(rho, 4), round(p, 4), len(x))
    out["spearman vs unusual"] = pd.DataFrame(sp, index=["rho", "p", "n"]).T
    for k in ["wd", "yr", "coin"]:
        r = d.groupby(k)["un"].agg(["size", "mean", "std"])
        r["t"] = r["mean"] / (r["std"] / np.sqrt(r["size"]))
        out["by " + k] = r.round(4)
    # book: days, gain by in-position and regime
    dd = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy()
            b["g"] = b["postRebalance_current_allocation"] * (b["close"].shift(-1) / b["close"] - 1)
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            dd.append(b[["g", "inreg", "postRebalance_current_allocation"]])
    dd = pd.concat(dd).dropna()
    out["bar gain in regime, held"] = dd[dd.postRebalance_current_allocation != 0].groupby("inreg")["g"].agg(["size", "mean", "std"]).round(5)
    return out
