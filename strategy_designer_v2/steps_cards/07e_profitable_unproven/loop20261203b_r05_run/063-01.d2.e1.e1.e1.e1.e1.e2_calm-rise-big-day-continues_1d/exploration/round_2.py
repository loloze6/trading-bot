def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, ws in data["bars"].items():
        for w, b in ws.items():
            b = b.copy()
            b["ts"] = pd.to_datetime(b["timestamp"])
            b["day"] = b["ts"].dt.floor("D")
            d = b.groupby("day").last()
            r = d["close"].pct_change()
            d["z"] = r / r.rolling(20).std().shift(1)
            d["r10"] = d["close"] / d["close"].shift(10) - 1
            d["z10"] = d["r10"] / (r.rolling(20).std().shift(1) * np.sqrt(10))
            for h in [5, 10]:
                d[f"f{h}"] = d["close"].shift(-h) / d["close"] - 1
            d["nxt"] = d["close"].shift(-1) / d["close"] - 1
            d["pos"] = d["postRebalance_current_allocation"]
            d["inreg"] = (d["regime_trend"] == "rising") & (d["regime_agitation"] == "calm")
            d["coin"] = coin; d["w"] = w; d["year"] = d.index.year
            d["p"] = np.arange(len(d))
            rows.append(d.reset_index())
    D = pd.concat(rows, ignore_index=True)
    res = []
    for h in [5, 10]:
        drift = {c: D[(D.coin == c) & (D.p % h == 0)][f"f{h}"].dropna().mean() for c in D.coin.unique()}
        for off in range(h if h == 5 else 1):
            G = D[((D.p - off) % h == 0) & (D.p >= off) & D.inreg & D[f"f{h}"].notna() & D.z.notna()].copy()
            G["ex"] = G[f"f{h}"] - G.coin.map(drift)
            for var in ["z", "z10"]:
                g = G[G[var].notna()]
                sl = stats.linregress(g[var], g["ex"])
                gp = g[g[var] > 0]
                slp = stats.linregress(gp[var], gp["ex"]) if len(gp) > 5 else None
                res.append({"h": h, "offset": off, "var": var, "n": len(g), "slope_t_all": sl.slope / sl.stderr,
                            "n_pos": len(gp), "slope_t_pos": (slp.slope / slp.stderr) if slp else np.nan,
                            "ex_pos_%": gp["ex"].mean() * 100})
    out["grid phase robustness"] = pd.DataFrame(res).round(3)
    # all overlapping (info only) by coin and year, z>0 quintile style
    drift5 = {c: D[(D.coin == c) & (D.p % 5 == 0)]["f5"].dropna().mean() for c in D.coin.unique()}
    G = D[(D.p % 5 == 0) & D.inreg & D.f5.notna() & D.z.notna()].copy()
    G["ex"] = G.f5 - G.coin.map(drift5)
    G["zb"] = pd.cut(G.z, [-99, -1, 0, 1, 99])
    out["5d excess by z bucket"] = G.groupby("zb").ex.agg(["size", lambda x: x.mean() * 100, lambda x: x.mean() / x.std() * np.sqrt(len(x))]).round(3)
    G["z10b"] = pd.qcut(G.z10, 4)
    out["5d excess by 10d swing-scaled run quartile"] = G.groupby("z10b").ex.agg(["size", lambda x: x.mean() * 100, lambda x: x.mean() / x.std() * np.sqrt(len(x))]).round(3)
    g = G[G.z > 0]
    out["5d excess z>0 by coin"] = g.groupby("coin").ex.agg(["size", lambda x: x.mean() * 100]).round(3)
    out["5d excess z>0 by year"] = g.groupby("year").ex.agg(["size", lambda x: x.mean() * 100]).round(3)
    # book timing: days after big z vs not (regime days)
    R = D[D.inreg & D.nxt.notna()].copy()
    mu = D.groupby("coin").nxt.mean()
    R["timing"] = R.pos * (R.nxt - R.coin.map(mu))
    R["zrec"] = R.groupby(["coin", "w"]).z.transform(lambda s: s.rolling(5, min_periods=1).max())
    R["zrb"] = pd.cut(R.zrec, [-99, 0, 1, 2, 99])
    out["book timing by max z of last 5 days (bps)"] = R.groupby("zrb").agg(n=("timing", "size"), pos=("pos", "mean"), timing_bps=("timing", lambda x: x.mean() * 1e4), nxt_bps=("nxt", lambda x: x.mean() * 1e4)).round(2)
    return out
