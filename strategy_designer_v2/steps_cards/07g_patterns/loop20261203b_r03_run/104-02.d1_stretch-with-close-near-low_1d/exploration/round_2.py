def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = 5
    drift = {}
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b.reset_index(drop=True)["close"]
            allr.extend((c.shift(-H) / c - 1).iloc[::H].dropna().tolist())
        drift[coin] = np.mean(allr)
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            cl, hi, lo = b["close"], b["high"], b["low"]
            r1 = cl.pct_change(); sd20 = r1.rolling(20).std()
            hh3 = hi.rolling(3).max(); ll3 = lo.rolling(3).min()
            f = pd.DataFrame({"coin": coin, "win": w,
                "rng3": (hh3 - ll3) / cl / sd20,
                "loc3": (cl - (hh3 + ll3) / 2) / ((hh3 - ll3) / 2),
                "ret3": (cl / cl.shift(3) - 1) / sd20,
                "fwd": cl.shift(-H) / cl - 1,
                "ra": (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated"),
                "pos": np.arange(len(b))})
            f["ex"] = f["fwd"] - drift[coin]
            rows.append(f)
    d = pd.concat(rows)
    out = {}
    # every grid offset, to see whether results are stable across offsets
    res = {}
    for off in range(H):
        g = d[(d.pos % H == off) & d.ra & d.fwd.notna()].replace([np.inf, -np.inf], np.nan).dropna()
        hi_ = g[g.loc3 >= 0]; lo_ = g[g.loc3 < 0]
        sl = stats.linregress(g.rng3, g.ex)
        gp = g.copy(); gp["sc"] = gp.rng3 * gp.loc3.clip(lower=0)
        sl2 = stats.linregress(gp.sc, gp.ex)
        sl3 = stats.linregress(g.ret3, g.ex)
        res[off] = {"n": len(g), "hi_minus_lo": hi_.ex.mean() - lo_.ex.mean(),
                    "welch_t": stats.ttest_ind(hi_.ex, lo_.ex, equal_var=False).statistic,
                    "rng3_t": sl.slope / sl.stderr, "rng3xhigh_t": sl2.slope / sl2.stderr,
                    "ret3_t": sl3.slope / sl3.stderr}
    out["by_offset"] = pd.DataFrame(res).T
    # book: trade outcome
    tr = []
    for coin, wins in data["trades"].items():
        for w, t in wins.items():
            if len(t): tr.append(t.assign(coin=coin, win=w))
    if tr:
        t = pd.concat(tr)
        out["trades"] = t.groupby("win")["net_profit_loss_percent"].agg(["count", "mean", "sum"])
        out["trades_all"] = pd.Series({"n": len(t), "mean_net": t.net_profit_loss_percent.mean(),
            "t": stats.ttest_1samp(t.net_profit_loss_percent, 0).statistic,
            "win_share": (t.net_profit_loss_percent > 0).mean(),
            "mean_days": t.duration_minutes.mean() / 1440})
    return out
