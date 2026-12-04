def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 3
    rows = []
    daysrows = []
    for coin, wins in data["bars"].items():
        allgrid = []
        per = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["r1"] = c.pct_change()
            b["r3p"] = c / c.shift(3) - 1
            b["r10p"] = c / c.shift(10) - 1
            hh = b["high"].rolling(10).max(); ll = b["low"].rolling(10).min()
            b["rp10"] = (c - ll) / (hh - ll)
            hh20 = b["high"].rolling(20).max(); ll20 = b["low"].rolling(20).min()
            b["rp20"] = (c - ll20) / (hh20 - ll20)
            b["clv"] = (c - b["low"]) / (b["high"] - b["low"])
            vol = b["r1"].rolling(20).std()
            b["r1z"] = b["r1"] / vol
            b["volrel"] = vol / b["r1"].rolling(60, min_periods=30).std()
            b["width"] = (b["high"] - b["low"]) / c.shift(1) / vol
            b["fwd"] = c.shift(-H) / c - 1
            b["fwd1"] = c.shift(-1) / c - 1
            b["wd"] = pd.to_datetime(b["timestamp"]).dt.weekday
            b["year"] = pd.to_datetime(b["timestamp"]).dt.year
            b["win"] = w
            b["coin"] = coin
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            g = b.iloc[::H].copy()
            g = g[g["fwd"].notna()]
            per.append(g)
        cg = pd.concat(per)
        cg["exc"] = cg["fwd"] - cg["fwd"].mean()
        rows.append(cg)
    G = pd.concat(rows)
    R = G[G["inreg"]].copy()
    out = {}
    out["n regime grid cases"] = len(R)
    out["mean exc all regime"] = R["exc"].mean()

    def bucket(col, q=4, sub=None):
        d = R if sub is None else sub
        d = d[d[col].notna()].copy()
        d["b"] = pd.qcut(d[col], q, labels=False, duplicates="drop")
        t = d.groupby("b").agg(lo=(col, "min"), hi=(col, "max"), n=("exc", "size"),
                               mean=("exc", "mean"), sd=("exc", "std"))
        t["t"] = t["mean"] / (t["sd"] / np.sqrt(t["n"]))
        s = stats.linregress(d[col], d["exc"])
        t["slope_t_all"] = s.slope / s.stderr
        return t.drop(columns="sd")

    for col in ["r1z", "rp10", "rp20", "clv", "r3p", "r10p", "volrel", "width"]:
        out["by " + col] = bucket(col)
    down = R[R["r1"] < 0]
    up = R[R["r1"] > 0]
    out["down days by rp10"] = bucket("rp10", 3, down)
    out["up days by rp10"] = bucket("rp10", 3, up)
    out["down days by clv"] = bucket("clv", 3, down)
    out["down days by r10p"] = bucket("r10p", 3, down)
    wd = R.groupby("wd")["exc"].agg(["size", "mean", "std"])
    wd["t"] = wd["mean"] / (wd["std"] / np.sqrt(wd["size"]))
    out["by weekday"] = wd.drop(columns="std")
    yr = R.groupby("year")["exc"].agg(["size", "mean"])
    out["by year"] = yr
    cn = R.groupby("coin")["exc"].agg(["size", "mean"])
    out["by coin"] = cn
    # book days in regime
    bd = []
    for coin, wins in data["days"].items():
        for w, d in wins.items():
            bb = data["bars"][coin][w]
            d = d.copy()
            d["inreg"] = ((bb["regime_trend"] == "choppy") & (bb["regime_agitation"] == "agitated")).values[:len(d)] if len(bb) == len(d) else np.nan
            d["coin"] = coin
            bd.append(d)
    D = pd.concat(bd)
    D = D[D["inreg"] == True]
    out["book days in regime"] = len(D)
    out["book mean ret, coin mean ret (bps)"] = f"{D['book_return'].mean()*1e4:.2f}, {D['coin_return'].mean()*1e4:.2f}"
    return out
