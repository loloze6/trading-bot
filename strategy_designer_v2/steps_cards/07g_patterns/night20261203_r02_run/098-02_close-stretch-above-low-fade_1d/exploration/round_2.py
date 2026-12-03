def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True).copy()
            c = b["close"]; h = b["high"]; l = b["low"]
            b["coin"] = coin; b["win"] = w
            b["nxt"] = c.shift(-1) / c - 1
            b["nxt3"] = c.shift(-3) / c - 1
            b["nxt5"] = c.shift(-5) / c - 1
            rng = h - l
            mr = rng.shift(1).rolling(30, min_periods=20).mean()
            for p in (50, 100, 200):
                ma = c.rolling(p, min_periods=int(p * 0.8)).mean()
                b[f"dist{p}"] = (c - ma) / (mr)
            b["r20_rel"] = (c / c.shift(20) - 1) / (mr / c.shift(20))
            b["r60_rel"] = (c / c.shift(60) - 1) / (mr / c.shift(60))
            b["dd60"] = (c / c.rolling(60, min_periods=40).max() - 1) / (mr / c)
            cc = ((b.regime_trend == "choppy") & (b.regime_agitation == "calm")).astype(int)
            grp = (cc != cc.shift()).cumsum()
            b["age"] = cc.groupby(grp).cumsum()
            b["inc"] = cc
            b["pos"] = b["postRebalance_current_allocation"]
            b["gain"] = b["pos"] * b["nxt"]
            b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            b["idx"] = np.arange(len(b))
            rows.append(b)
    a = pd.concat(rows, ignore_index=True)
    out = {}
    for hh in ("nxt", "nxt3", "nxt5"):
        a["ex_" + hh] = a[hh] - a["coin"].map(a.groupby("coin")[hh].mean())
    cc = a[a.inc == 1]
    def tday(d, col):
        s = d.groupby("day")[col].sum()
        return s.mean() / (s.std(ddof=1) / np.sqrt(len(s))) if len(s) > 2 else np.nan
    res = []
    for hh, k in (("nxt", 1), ("nxt3", 3), ("nxt5", 5)):
        d = cc[(cc.idx % k == 0)].dropna(subset=["ex_" + hh])
        res.append({"h": hh, "n": len(d), "mean_ex_bps": d["ex_" + hh].mean() * 1e4,
                    "mean_raw_bps": d[hh].mean() * 1e4, "t_day": tday(d, "ex_" + hh),
                    "share_neg": (d[hh] < 0).mean()})
    out["regime_drift"] = pd.DataFrame(res).set_index("h")
    out["drift_by_coin_3d"] = cc[cc.idx % 3 == 0].groupby("coin")["ex_nxt3"].agg(["size", "mean"])
    feats = ["dist50", "dist100", "dist200", "r20_rel", "r60_rel", "dd60", "age"]
    rr = []
    for f in feats:
        for hh, k in (("nxt", 1), ("nxt3", 3)):
            d = cc[cc.idx % k == 0].dropna(subset=[f, "ex_" + hh]).copy()
            if len(d) < 50: continue
            d["xc"] = (d[f].rank(pct=True) - 0.5) * (d["ex_" + hh] - d["ex_" + hh].mean())
            q = pd.qcut(d[f], 5, labels=False, duplicates="drop")
            qm = d.groupby(q)["ex_" + hh].mean() * 1e4
            rr.append({"feat": f, "h": hh, "n": len(d), "t": tday(d, "xc"),
                       **{f"q{int(i)+1}": v for i, v in qm.items()}})
    out["features"] = pd.DataFrame(rr).set_index(["feat", "h"])
    act = cc.dropna(subset=["gain"])
    out["book_gain_by_coin"] = act.groupby("coin").agg(n=("gain", "size"), gain_bps=("gain", lambda s: s.mean() * 1e4), pos=("pos", "mean"))
    return out
