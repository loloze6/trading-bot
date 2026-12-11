def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float)
            pos = b["postRebalance_current_allocation"].astype(float).fillna(0)
            v = b["postRebalance_total_value"].astype(float)
            reg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            dr = c / c.shift(1) - 1
            sd30 = dr.rolling(30).std()
            # regime age in days within window
            age = np.zeros(len(b)); a = 0
            for i in range(len(b)):
                a = a + 1 if reg[i] else 0
                age[i] = a
            df = pd.DataFrame({"coin": coin, "w": w, "i": np.arange(len(b)), "reg": reg, "pos": pos,
                               "r1": c.shift(-1) / c - 1, "book": v.shift(-1) / v - 1,
                               "z1": dr / sd30,
                               "z3": (c / c.shift(3) - 1) / (sd30 * np.sqrt(3)),
                               "z10": (c / c.shift(10) - 1) / (sd30 * np.sqrt(10)),
                               "z30": (c / c.shift(30) - 1) / (sd30 * np.sqrt(30)),
                               "dd20": (c / c.rolling(20).max() - 1) / sd30,
                               "age": age,
                               "f3": c.shift(-3) / c - 1, "f5": c.shift(-5) / c - 1, "f10": c.shift(-10) / c - 1})
            rows.append(df)
    D = pd.concat(rows, ignore_index=True)
    for h in ["r1", "f3", "f5", "f10"]:
        D["ex_" + h] = D[h] - D.groupby("coin")[h].transform("mean")
    R = D[D.reg].dropna(subset=["book", "r1"])
    # leave out windows / coins
    out["book_mean_bps_leave_one"] = pd.Series({**{"all": R.book.mean()*1e4},
        **{"no_" + w: R[R.w != w].book.mean()*1e4 for w in R.w.unique()},
        **{"no_" + c: R[R.coin != c].book.mean()*1e4 for c in R.coin.unique()}})
    # gross by regime age bucket
    R = R.copy()
    R["ageb"] = pd.cut(R.age, [0, 10, 20, 40, 80, 999])
    out["by_age"] = R.groupby("ageb").apply(lambda g: pd.Series({"n": len(g), "book_bps": g.book.mean()*1e4,
                    "gross_bps": (g.pos*g.r1).mean()*1e4, "coin_bps": g.r1.mean()*1e4, "avgpos": g.pos.mean()}))
    # graded situations, non-overlapping grids per horizon, in regime: slope t of excess on each situation (sign: fall positive)
    res = {}
    for h, col in [(3, "ex_f3"), (5, "ex_f5"), (10, "ex_f10")]:
        G = D[(D.i % h == 0) & D.reg].dropna(subset=[col])
        for s in ["z1", "z3", "z10", "z30", "dd20"]:
            g = G.dropna(subset=[s])
            x = -g[s]
            lr = stats.linregress(x, g[col])
            # quintile spread
            q = pd.qcut(x, 3, labels=False, duplicates="drop")
            res[(s, h)] = {"n": len(g), "slope_t": lr.slope / lr.stderr, "corr": lr.rvalue,
                           "ex_top_third_bps": g[col][q == q.max()].mean()*1e4,
                           "ex_bottom_third_bps": g[col][q == 0].mean()*1e4,
                           "ex_all_bps": g[col].mean()*1e4}
    out["graded_in_regime"] = pd.DataFrame(res).T
    # coin-days in regime split by 10-day and 30-day scaled return sign: book gross
    R["z10s"] = pd.cut(-R.z10, [-99, -1, 0, 1, 99])
    out["by_fall10"] = R.groupby("z10s").apply(lambda g: pd.Series({"n": len(g), "gross_bps": (g.pos*g.r1).mean()*1e4,
                    "coin_bps": g.r1.mean()*1e4, "t_coin": stats.ttest_1samp(g.r1, 0).statistic, "avgpos": g.pos.mean()}))
    R["dds"] = pd.qcut(-R.dd20, 4)
    out["by_dd20"] = R.groupby("dds").apply(lambda g: pd.Series({"n": len(g), "gross_bps": (g.pos*g.r1).mean()*1e4,
                    "coin_bps": g.r1.mean()*1e4, "t_coin": stats.ttest_1samp(g.r1, 0).statistic, "avgpos": g.pos.mean()}))
    out["by_window_coin_n"] = R.groupby(["w", "coin"]).agg(n=("book", "size"), book_sum=("book", "sum"), coin_sum=("r1", "sum"))
    return out
