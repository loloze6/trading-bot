def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            c = b["close"].astype(float)
            r1 = c.pct_change()
            nxt = c.shift(-1) / c - 1
            sd = r1.rolling(30).std()
            z = (c / c.shift(14) - 1) / (sd * np.sqrt(14))
            reg = (b["regime_trend"] == "choppy") & (b["regime_agitation"] == "calm")
            # days since regime started (within window)
            grp = (reg != reg.shift()).cumsum()
            age = reg.groupby(grp).cumcount()
            pos = b["postRebalance_current_allocation"].astype(float).fillna(0)
            ma30 = c.rolling(30).mean()
            hi20 = c.rolling(20).max(); lo20 = c.rolling(20).min()
            rng = (c - lo20) / (hi20 - lo20)
            d = pd.DataFrame({"coin": coin, "win": w, "year": pd.to_datetime(b["timestamp"]).dt.year,
                              "pos": pos, "nxt": nxt, "reg": reg, "z": z, "age": age,
                              "above30": c / ma30 - 1, "rng": rng, "i": np.arange(len(b)),
                              "f7": c.shift(-7) / c - 1, "f3": c.shift(-3) / c - 1,
                              "ts": pd.to_datetime(b["timestamp"]).dt.normalize()})
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    drift1 = D.dropna(subset=["nxt"]).groupby("coin").nxt.mean()
    R = D[D.reg & D.nxt.notna()].copy()
    R["g"] = R.pos * R.nxt
    R["u"] = R.nxt - R.coin.map(drift1)
    R["timing"] = R.pos * R.u
    # day-clustered book: mean across coins per day
    day = R.groupby("ts").agg(g=("g", "mean"), h=("nxt", "mean"), tm=("timing", "mean"))
    out["book by day (regime)"] = pd.Series({"days": len(day), "mean g bps": day.g.mean()*1e4,
        "t g": day.g.mean()/(day.g.std()/np.sqrt(len(day))), "mean hold bps": day.h.mean()*1e4,
        "timing bps": day.tm.mean()*1e4, "t timing": day.tm.mean()/(day.tm.std()/np.sqrt(len(day))),
        "sharpe g": day.g.mean()/day.g.std()*np.sqrt(365), "sharpe hold": day.h.mean()/day.h.std()*np.sqrt(365)})
    # leave one coin out
    lo = {}
    for cn in R.coin.unique():
        dd = R[R.coin != cn].groupby("ts").g.mean()
        lo[cn] = dd.mean()/dd.std()*np.sqrt(365)
    out["sharpe leaving one coin out"] = pd.Series(lo)
    # gain by regime age bucket and by range position
    R["ageb"] = pd.cut(R.age, [-1, 5, 15, 30, 60, 1000])
    out["by regime age"] = R.groupby("ageb").agg(n=("g", "size"), gain_bps=("g", lambda x: x.mean()*1e4),
        timing_bps=("timing", lambda x: x.mean()*1e4), u_bps=("u", lambda x: x.mean()*1e4),
        inpos=("pos", lambda x: (x.abs() > 1e-6).mean()))
    R["rngb"] = pd.cut(R.rng, [-0.01, 0.33, 0.67, 0.9, 1.0])
    out["by 20d range position"] = R.groupby("rngb").agg(n=("g", "size"), gain_bps=("g", lambda x: x.mean()*1e4),
        u_bps=("u", lambda x: x.mean()*1e4), inpos=("pos", lambda x: (x.abs() > 1e-6).mean()))
    # non-overlapping 7d and 3d grid, unusual move by range position and by regime age, signal-free
    res = []
    for h in (3, 7):
        G = D[D.reg & (D.i % h == 0)].dropna(subset=[f"f{h}", "rng"]).copy()
        dr = D[D.i % h == 0].dropna(subset=[f"f{h}"]).groupby("coin")[f"f{h}"].mean()
        G["u"] = G[f"f{h}"] - G.coin.map(dr)
        for name, col, bins in (("rng", "rng", [-0.01, 0.33, 0.67, 1.0]),
                                ("age", "age", [-1, 10, 30, 1000]),
                                ("above30", "above30", [-1, -0.05, 0, 0.05, 5])):
            G["b"] = pd.cut(G[col], bins)
            for bb, gg in G.groupby("b"):
                res.append({"h": h, "by": name, "bin": str(bb), "n": len(gg), "u_pct": gg.u.mean()*100,
                            "t": gg.u.mean()/(gg.u.std()/np.sqrt(len(gg))) if len(gg) > 2 else np.nan})
            res.append({"h": h, "by": name, "bin": "corr", "n": len(G),
                        "u_pct": G[[col, "u"]].corr().iloc[0, 1], "t": np.nan})
    out["regime grid"] = pd.DataFrame(res)
    # trades: concentration
    T = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): T.append(t.assign(coin=coin, win=w))
    T = pd.concat(T, ignore_index=True)
    p = T.net_profit_loss_percent.astype(float).sort_values(ascending=False)
    out["trades"] = pd.Series({"n": len(p), "sum": p.sum(), "top3": p.head(3).sum(), "top10": p.head(10).sum(),
                               "median": p.median(), "win share": (p > 0).mean(),
                               "mean days": T.duration_minutes.astype(float).mean()/1440})
    return out
