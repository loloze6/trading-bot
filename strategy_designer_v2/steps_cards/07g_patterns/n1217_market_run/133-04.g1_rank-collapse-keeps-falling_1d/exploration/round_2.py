def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H = 3
    frames = []
    for coin, wins in data["bars"].items():
        allr = []
        loc = []
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].values.astype(float)
            n = len(b)
            fwd = np.full(n, np.nan); fwd[:n-H] = c[H:] / c[:n-H] - 1
            fwd1 = np.full(n, np.nan); fwd1[:n-1] = c[1:] / c[:n-1] - 1
            r1 = pd.Series(c).pct_change().values
            r5 = pd.Series(c).pct_change(5).values
            r10 = pd.Series(c).pct_change(10).values
            rk = pd.to_numeric(b["coin_rank"], errors="coerce").values
            rkp = pd.Series(rk).shift(1).values
            rk5 = pd.Series(rk).rolling(5).mean().values
            grid = (np.arange(n) % H) == 0
            alloc = b["postRebalance_current_allocation"].values.astype(float)
            pv = b["postRebalance_total_value"].values.astype(float)
            d = pd.DataFrame({"coin": coin, "w": w, "fwd": fwd, "fwd1": fwd1, "r1": r1, "r5": r5, "r10": r10,
                              "rk": rk, "rkp": rkp, "rk5": rk5, "grid": grid, "fc": b["forecast"].values,
                              "alloc": alloc, "pos_gain": alloc * fwd1,
                              "trend": b["regime_trend"].values, "agit": b["regime_agitation"].values,
                              "day": pd.to_datetime(b["timestamp"]).dt.floor("D").values,
                              "year": pd.to_datetime(b["timestamp"]).dt.year.values})
            loc.append(d)
            allr.extend(list(fwd[grid & ~np.isnan(fwd)]))
        drift = np.mean(allr); sd = np.std(allr, ddof=1)
        for d in loc:
            d["ex"] = d["fwd"] - drift; d["z"] = d["ex"] / sd
            frames.append(d)
    D = pd.concat(frames, ignore_index=True)
    D["chg"] = D["rk"] - D["rkp"]
    G = D[D["grid"] & D["fwd"].notna()].copy()

    def ct(sub, col="ex"):
        m = sub[col].mean()
        dev = sub.groupby("day")[col].apply(lambda x: (x - m).sum())
        J = len(dev)
        if J < 3: return np.nan
        se = np.sqrt((dev**2).sum() * J / (J - 1)) / len(sub)
        return m / se
    res = {}
    # 1. regime bars (fc<0): all bars, any grid offset (check robustness of grid)
    A_all = D[(D["fc"] < 0) & D["fwd"].notna()]
    out = []
    for off in range(3):
        sub = D[(D["fc"] < 0) & D["fwd"].notna() & ((D.groupby(["coin","w"]).cumcount() % 3) == off)]
        out.append({"grid offset": off, "n": len(sub), "fall%": -100*sub["ex"].mean(), "t_fall": -ct(sub)})
    res["active bars by grid offset (fall = -excess)"] = pd.DataFrame(out)
    res["active all bars"] = pd.Series({"n": len(A_all), "fall%": -100*A_all["ex"].mean(), "fall1d%": -100*A_all["fwd1"].mean()})
    # graded inside active: places lost halves
    A_all = A_all.copy(); A_all["lost"] = -A_all["chg"]
    A_all["half"] = (A_all["lost"] > A_all["lost"].median()).astype(int)
    out = []
    for k, sub in A_all.groupby("half"):
        out.append({"upper half lost": k, "n": len(sub), "fall%": -100*sub["ex"].mean(), "t": -ct(sub)})
    res["active by places-lost half"] = pd.DataFrame(out)
    out = []
    for k, sub in A_all.groupby("year"):
        out.append({"year": k, "n": len(sub), "fall%": -100*sub["ex"].mean()})
    res["active by year"] = pd.DataFrame(out)
    # 2. book gain on active days vs following days
    P = D[D["alloc"].abs() > 1e-9]
    res["position gain on bars in position"] = pd.Series({"n": len(P), "mean gain bps": 1e4*P["pos_gain"].mean(),
                          "mean alloc": P["alloc"].mean(), "short share": (P["alloc"] < 0).mean()})
    # 3. rank change continuous across all grid bars: deciles
    G["chg_d"] = pd.qcut(G["chg"], 10, labels=False, duplicates="drop")
    out = []
    for k, sub in G.groupby("chg_d"):
        out.append({"chg decile": k, "n": len(sub), "mean chg": sub["chg"].mean(), "ex%": 100*sub["ex"].mean(), "t": ct(sub)})
    res["rank change deciles"] = pd.DataFrame(out)
    # 4. 5d / 10d own return momentum: top minus bottom quintile, by window halves
    for col in ["r5", "r10"]:
        G[col+"_q"] = pd.qcut(G[col], 5, labels=False, duplicates="drop")
        top = G[G[col+"_q"] == 4]; bot = G[G[col+"_q"] == 0]
        tw = stats.ttest_ind(top["ex"], bot["ex"], equal_var=False, nan_policy="omit")
        res[col+" top-bottom"] = pd.Series({"top%": 100*top["ex"].mean(), "bot%": 100*bot["ex"].mean(),
                                           "diff%": 100*(top["ex"].mean()-bot["ex"].mean()), "welch t": tw.statistic,
                                           "n": len(top)+len(bot),
                                           "spearman": stats.spearmanr(G[col], G["ex"], nan_policy="omit")[0]})
        out = []
        for (ag), sub in G.groupby("agit"):
            t_ = sub[sub[col+"_q"] == 4]; b_ = sub[sub[col+"_q"] == 0]
            out.append({"agit": ag, "n": len(t_)+len(b_), "diff%": 100*(t_["ex"].mean()-b_["ex"].mean()),
                        "welch t": stats.ttest_ind(t_["ex"], b_["ex"], equal_var=False).statistic})
        res[col+" top-bottom by agitation"] = pd.DataFrame(out)
    # 5. 5-day mean rank (persistent standing)
    G["rk5_q"] = pd.qcut(G["rk5"], 5, labels=False, duplicates="drop")
    out = []
    for k, sub in G.groupby("rk5_q"):
        out.append({"rk5 q": k, "n": len(sub), "ex%": 100*sub["ex"].mean(), "t": ct(sub)})
    res["5-day mean rank quintile"] = pd.DataFrame(out)
    out = []
    for (ag, k), sub in G.groupby(["agit", "rk5_q"]):
        out.append({"agit": ag, "rk5 q": k, "n": len(sub), "ex%": 100*sub["ex"].mean(), "t": ct(sub)})
    res["agitation x 5-day mean rank"] = pd.DataFrame(out)
    return res
