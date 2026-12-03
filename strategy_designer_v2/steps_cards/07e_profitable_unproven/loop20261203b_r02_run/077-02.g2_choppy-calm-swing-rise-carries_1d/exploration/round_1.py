def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []   # coin-day rows: coin, window, year, pos, next ret, regime ok, z, forecast
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            nxt = c.shift(-1) / c - 1
            z = (c / c.shift(14) - 1) / (r1.rolling(30).std() * np.sqrt(14))
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            pos = b["postRebalance_current_allocation"].astype(float).fillna(0)
            fwd = {h: c.shift(-h) / c - 1 for h in (1, 3, 7, 14)}
            yr = pd.to_datetime(b["timestamp"]).dt.year
            d = pd.DataFrame({"coin": coin, "win": w, "year": yr, "pos": pos, "nxt": nxt,
                              "reg": reg, "z": z, "fc": b["forecast"].astype(float),
                              "i": np.arange(len(b)), "ret14": c / c.shift(14) - 1,
                              "f1": fwd[1], "f3": fwd[3], "f7": fwd[7], "f14": fwd[14]})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    R = D[D.reg & D.nxt.notna()].copy()
    R["g"] = R.pos * R.nxt
    drift = D.dropna(subset=["nxt"]).groupby("coin").nxt.mean()
    R["drift"] = R.coin.map(drift)
    R["mkt"] = R.pos * R.drift
    out["book on regime coin-days"] = pd.Series({
        "coin-days": len(R), "share in position": (R.pos.abs() > 1e-6).mean(),
        "mean gain bps": R.g.mean() * 1e4, "t": stats.ttest_1samp(R.g, 0).statistic,
        "market part bps": R.mkt.mean() * 1e4, "mean pos": R.pos.mean(),
        "hold mean bps": R.nxt.mean() * 1e4, "coin drift all bps": D.nxt.mean() * 1e4})
    def grp(k):
        g = R.groupby(k).agg(n=("g", "size"), gain_bps=("g", lambda x: x.mean() * 1e4),
                             sum_gain=("g", "sum"), hold_bps=("nxt", lambda x: x.mean() * 1e4),
                             inpos=("pos", lambda x: (x.abs() > 1e-6).mean()))
        return g
    out["by coin"] = grp("coin")
    out["by window"] = grp("win")
    out["by year"] = grp("year")
    # concentration: top days
    s = R.g.sort_values(ascending=False)
    out["concentration"] = pd.Series({"total sum": s.sum(), "top5 sum": s.head(5).sum(),
                                      "top10 sum": s.head(10).sum(), "top20 sum": s.head(20).sum(),
                                      "bottom10 sum": s.tail(10).sum()})
    # in position: gain by position-size tercile and by z
    P = R[R.pos.abs() > 1e-6].copy()
    P["zq"] = pd.qcut(P.z, 4, duplicates="drop")
    out["in pos by z quartile"] = P.groupby("zq").agg(n=("g", "size"), gain_bps=("g", lambda x: x.mean()*1e4),
                                                      nxt_bps=("nxt", lambda x: x.mean()*1e4), pos=("pos", "mean"))
    # signal-free: all regime coin-days, forward returns by z bucket on non-overlapping grid per horizon
    res = []
    for h in (1, 3, 7, 14):
        G = D[D.reg & (D.i % h == 0)].dropna(subset=["z", f"f{h}"]).copy()
        dr = D[(D.i % h == 0)].dropna(subset=[f"f{h}"]).groupby("coin")[f"f{h}"].mean()
        G["u"] = G[f"f{h}"] - G.coin.map(dr)
        G["zb"] = pd.cut(G.z, [-np.inf, -1, 0, 1, 2, np.inf])
        for zb, gg in G.groupby("zb"):
            res.append({"h": h, "zbin": str(zb), "n": len(gg), "unusual_pct": gg.u.mean()*100,
                        "t": gg.u.mean() / (gg.u.std(ddof=1) / np.sqrt(len(gg))) if len(gg) > 2 else np.nan})
        res.append({"h": h, "zbin": "corr z,u", "n": len(G), "unusual_pct": np.corrcoef(G.z, G.u)[0, 1], "t": np.nan})
    out["regime grid by z"] = pd.DataFrame(res)
    return out
