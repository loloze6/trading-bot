def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    rows = []
    for coin, wins in data["bars"].items():
        allret = []
        for w, b in wins.items():
            c = b["close"].values
            for i in range(0, len(c) - H, H):
                allret.append(c[i + H] / c[i] - 1)
        drift = np.mean(allret)
        usual = np.std(allret, ddof=1)
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            rng = b["high"] - b["low"]
            b["rr"] = rng / rng.rolling(20, min_periods=20).mean()
            b["loc"] = (b["close"] - b["low"]) / rng.replace(0, np.nan)
            b["r20"] = b["close"].pct_change(20)
            b["hi20"] = b["close"] / b["high"].rolling(20).max() - 1
            b["hi20s"] = b["hi20"] / (b["close"].pct_change().rolling(20).std())
            b["fwd"] = b["close"].shift(-H) / b["close"] - 1
            b["pos"] = np.arange(len(b))
            b["inreg"] = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            b = b[b["inreg"]].dropna(subset=["fwd"])
            b = b.assign(coin=coin, win=w, un=(b["fwd"] - drift), st=(b["fwd"] - drift) / usual)
            rows.append(b)
    d = pd.concat(rows)
    out = {}
    def tq(x, col, q=4):
        x = x.dropna(subset=[col])
        x = x.assign(b=pd.qcut(x[col], q, labels=False, duplicates="drop"))
        r = x.groupby("b").agg(n=("un", "size"), mean=("un", "mean"), sd=("un", "std"))
        r["t"] = r["mean"] / (r["sd"] / np.sqrt(r["n"]))
        return r.drop(columns="sd").round(4)
    # robustness of hi20 across the 5 grid offsets
    res = []
    for off in range(H):
        g = d[d["pos"] % H == off]
        for col in ["hi20", "hi20s", "r20", "rr"]:
            x = g.dropna(subset=[col])
            rho, p = stats.spearmanr(x[col], x["un"])
            top = x[x[col] >= x[col].quantile(0.5)]["un"].mean()
            bot = x[x[col] < x[col].quantile(0.5)]["un"].mean()
            res.append((off, col, len(x), round(rho, 3), round(p, 3), round(top - bot, 4)))
    out["by offset"] = pd.DataFrame(res, columns=["off", "col", "n", "rho", "p", "top-bot"])
    g0 = d[d["pos"] % H == 0]
    out["hi20 q grid0"] = tq(g0, "hi20s")
    # by coin and window-group, top-half minus bottom-half hi20 on grid 0
    rr = []
    for k, x in g0.dropna(subset=["hi20"]).groupby("coin"):
        m = x["hi20"].median()
        rr.append((k, len(x), round(x[x.hi20 >= m]["un"].mean() - x[x.hi20 < m]["un"].mean(), 4)))
    out["hi20 by coin"] = pd.DataFrame(rr, columns=["coin", "n", "top-bot"])
    rr = []
    for k, x in g0.dropna(subset=["hi20"]).groupby("win"):
        if len(x) < 6: continue
        m = x["hi20"].median()
        rr.append((k, len(x), round(x[x.hi20 >= m]["un"].mean() - x[x.hi20 < m]["un"].mean(), 4)))
    out["hi20 by window"] = pd.DataFrame(rr, columns=["win", "n", "top-bot"])
    # wide day x close location (the brief), grid 0
    x = g0.dropna(subset=["rr", "loc"])
    x = x.assign(w=np.where(x.rr >= x.rr.median(), "wide", "narrow"), l=np.where(x["loc"] >= 0.5, "high", "low"))
    r = x.groupby(["w", "l"])["un"].agg(["size", "mean", "std"])
    r["t"] = r["mean"] / (r["std"] / np.sqrt(r["size"]))
    out["wide x loc"] = r.round(4)
    return out
