def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    hs = [1, 2, 3, 5, 10]
    rows = []
    allret = {h: {} for h in hs}
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.sort_values("timestamp").reset_index(drop=True)
            rng = b["high"] - b["low"]
            base = rng.shift(1).rolling(30, min_periods=20).mean()
            ret1 = b["close"].pct_change()
            absbase = ret1.abs().shift(1).rolling(30, min_periods=20).mean()
            df = pd.DataFrame({
                "coin": coin, "win": w, "pos": np.arange(len(b)),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "down": ret1 < 0,
                "score": (b["high"] - b["close"]) / base,
                "dropz": -ret1 / absbase,
                "ret1": ret1,
            })
            # first wide day: no other down day with dropz>1.5 in prior 20 bars
            big = (df["dropz"] > 1.5) & df["down"]
            df["prior_big"] = big.shift(1).rolling(20, min_periods=1).sum().fillna(0)
            for h in hs:
                df[f"f{h}"] = b["close"].shift(-h) / b["close"] - 1
                g = df[(df.pos % h == 0)][f"f{h}"].dropna()
                allret[h].setdefault(coin, []).extend(g.tolist())
            rows.append(df)
    d = pd.concat(rows, ignore_index=True)
    drift = {h: {c: np.mean(v) for c, v in allret[h].items()} for h in hs}
    out = {}
    def summ(g, h, key):
        g = g.dropna(subset=[f"f{h}", key]).copy()
        g["u"] = -(g[f"f{h}"] - g.coin.map(drift[h]))
        return g
    res = []
    for reg in [("rising", "calm"), ("rising", "agitated")]:
        for h in hs:
            for off in range(min(h, 5)):
                pass
            # pool all grid offsets: report mean over offsets of stats
            stat = []
            for off in range(h):
                g = summ(d[((d.pos - off) % h == 0) & (d.trend == reg[0]) & (d.agit == reg[1]) & d.down], h, "dropz")
                if len(g) < 10: continue
                q = pd.qcut(g.dropz, 3, labels=False, duplicates="drop")
                s2 = g.u[q == 2]; s0 = g.u[q == 0]
                stat.append({"n": len(g), "u": g.u.mean(), "t": stats.ttest_1samp(g.u, 0).statistic,
                             "u_top": s2.mean(), "t_top": stats.ttest_1samp(s2, 0).statistic,
                             "u_bot": s0.mean(),
                             "rho": stats.spearmanr(g.dropz, g.u).correlation})
            if stat:
                r = pd.DataFrame(stat).mean(); r["reg"] = reg[0] + "_" + reg[1]; r["h"] = h; r["offsets"] = len(stat)
                res.append(r)
    out["dropz_by_regime_h_avg_offsets"] = pd.DataFrame(res).round(4)
    # h5, rising calm, first big drop vs repeated
    h = 5
    g = summ(d[(d.pos % h == 0) & (d.trend == "rising") & (d.agit == "calm") & d.down], h, "dropz")
    g["first"] = g.prior_big == 0
    g["bigz"] = pd.cut(g.dropz, [0, 1, 1.5, 100], labels=["<1", "1-1.5", ">1.5"])
    out["h5_RC_dropz_x_first"] = g.pivot_table(index="bigz", columns="first", values="u", aggfunc=["mean", "count"]).round(4)
    for hh in [2, 3]:
        gg = summ(d[(d.pos % hh == 0) & (d.trend == "rising") & (d.agit == "calm") & d.down], hh, "dropz")
        gg["bigz"] = pd.cut(gg.dropz, [0, 1, 1.5, 100], labels=["<1", "1-1.5", ">1.5"])
        out[f"h{hh}_RC_by_dropz_bin"] = gg.groupby("bigz").u.agg(["count", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    out["h5_RC_by_dropz_bin"] = g.groupby("bigz").u.agg(["count", "mean", lambda s: s.mean()/s.std()*np.sqrt(len(s))]).round(4)
    out["h5_RC_by_dropz_bin_coin"] = g[g.bigz == ">1.5"].groupby("coin").u.agg(["count", "mean"]).round(4)
    return out
