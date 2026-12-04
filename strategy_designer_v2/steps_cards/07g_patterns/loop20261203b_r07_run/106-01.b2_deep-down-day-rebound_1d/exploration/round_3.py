def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    allb = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"]
            b["r1"] = c.pct_change()
            vol = b["r1"].rolling(20).std()
            b["fz"] = -b["r1"] / vol
            hh = b["high"].rolling(10).max(); ll = b["low"].rolling(10).min()
            b["dh10"] = (hh / c - 1) / vol
            b["rp10"] = (c - ll) / (hh - ll)
            b["f1"] = c.shift(-1) / c - 1
            b["f2"] = c.shift(-2) / c - 1
            b["coin"] = coin; b["win"] = w
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["year"] = b["day"].dt.year
            b["inreg"] = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "agitated")
            allb.append(b)
    B = pd.concat(allb, ignore_index=True)
    B = B[B["f1"].notna()].copy()
    B["exc"] = B["f1"] - B.groupby("coin")["f1"].transform("mean")
    R = B[B["inreg"] & B["r1"].notna()].copy()
    R["down"] = R["r1"] < 0

    def clt(d, y="exc"):
        s = d.groupby("day")[y].sum()
        return s.mean() / (s.std() / np.sqrt(len(s))), len(s)
    t = R.groupby("down")["exc"].agg(["size", "mean"])
    t["mean"] *= 1e4
    t["t_day"] = [clt(R[R["down"] == k])[0] for k in t.index]
    t["days"] = [clt(R[R["down"] == k])[1] for k in t.index]
    out["H1 next-day excess (bps) after down vs up days"] = t
    W = R.copy(); W["sgn"] = np.where(W["down"], 1.0, -1.0)
    W["d"] = W["exc"] * W["sgn"]
    out["down minus up, day-clustered t"] = "%.2f over %d days" % clt(W, "d")
    out["H1 down-minus-up by year (bps)"] = (R.groupby(["year", "down"])["exc"].mean().unstack() * 1e4)
    out["H1 down-minus-up by coin (bps)"] = (R.groupby(["coin", "down"])["exc"].mean().unstack() * 1e4)
    dn = R[R["down"]].dropna(subset=["fz", "dh10"]).copy()
    dn["q"] = pd.qcut(dn["fz"], 4, labels=False)
    g = dn.groupby("q").agg(lo=("fz", "min"), hi=("fz", "max"), n=("exc", "size"), mean=("exc", "mean"))
    g["mean"] *= 1e4
    out["down days H1 by fall size (bps)"] = g
    dn["q2"] = pd.qcut(dn["dh10"], 4, labels=False)
    g2 = dn.groupby("q2").agg(lo=("dh10", "min"), hi=("dh10", "max"), n=("exc", "size"), mean=("exc", "mean"))
    g2["mean"] *= 1e4
    out["down days H1 by distance below 10d high (bps)"] = g2
    # day-clustered slope t: demean fz, product per day
    for col in ["fz", "dh10"]:
        x = dn[col] - dn[col].mean()
        dn["p"] = x * (dn["exc"] - dn["exc"].mean())
        s = dn.groupby("day")["p"].sum()
        out[f"down H1 {col} slope day-clustered t"] = "%.2f (%d days)" % (s.mean() / (s.std() / np.sqrt(len(s))), len(s))
    # 2-day horizon, down days, fall size halves
    d2 = R[R["down"] & R["f2"].notna()].copy()
    d2["e2"] = d2["f2"] - B.groupby("coin")["f2"].transform("mean").reindex(d2.index)
    d2["big"] = d2["fz"] > d2["fz"].median()
    out["down days H2 excess by fall half (bps)"] = d2.groupby("big")["e2"].agg(["size", "mean"]).assign(mean=lambda x: x["mean"] * 1e4)
    return out
