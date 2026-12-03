def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out = {}
    bars = data["bars"]
    cases = []
    for h in [3, 5, 10]:
        for c in bars:
            allr = []
            for w, b in bars[c].items():
                cl = b["close"].values
                allr += [cl[i+h]/cl[i]-1 for i in range(0, len(cl)-h, h)]
            drift = np.mean(allr)
            for w, b in bars[c].items():
                b = b.reset_index(drop=True)
                cl = b["close"]; r = cl.pct_change()
                sd = r.rolling(20).std()
                width = ((b["high"]-b["low"])/cl)/sd
                up20 = cl/cl.shift(20)-1
                mom = up20/(sd*np.sqrt(20))
                hi20 = b["high"].rolling(20).max(); lo20 = b["low"].rolling(20).min()
                near = (cl-lo20)/(hi20-lo20)
                reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
                for i in range(0, len(b)-h, h):
                    if reg[i] and not np.isnan(mom[i]):
                        cases.append(dict(h=h, coin=c, w=w, width=width[i], up20=up20[i], mom=mom[i], near=near[i],
                            ex=cl[i+h]/cl[i]-1-drift, pos=b["postRebalance_current_allocation"][i]))
    C = pd.DataFrame(cases)
    res = []
    for h, g in C.groupby("h"):
        for var in ["up20", "mom", "near", "width"]:
            gg = g.dropna(subset=[var])
            q = pd.qcut(gg[var].rank(method="first"), 3, labels=[1, 2, 3])
            top = gg[q == 3].ex; bot = gg[q == 1].ex
            res.append(dict(h=h, var=var, n=len(gg), bot=bot.mean(), mid=gg[q == 2].ex.mean(), top=top.mean(),
                t_tb=stats.ttest_ind(top, bot, equal_var=False).statistic,
                rho=stats.spearmanr(gg[var], gg.ex).correlation))
    out["grad_by_var"] = pd.DataFrame(res)
    g = C[(C.h == 5)]
    gp = g[g.up20 > 0]
    q = pd.qcut(gp.width.rank(method="first"), 3, labels=[1, 2, 3])
    out["h5_up20pos_width_terc"] = gp.groupby(q).ex.agg(["size", "mean"])
    q2 = pd.qcut(gp.up20.rank(method="first"), 3, labels=[1, 2, 3])
    out["h5_up20pos_mom_terc"] = gp.groupby(q2).ex.agg(["size", "mean"])
    # windows without w16 for momentum
    for h in [5, 10]:
        gg = C[(C.h == h) & (C.w != "w16")]
        q = pd.qcut(gg.up20.rank(method="first"), 3, labels=[1, 2, 3])
        out[f"h{h}_up20_terc_ex_w16"] = gg.groupby(q).ex.agg(["size", "mean"])
    out["h5_up20_terc_by_window"] = g.assign(q=pd.qcut(g.up20.rank(method="first"), 3, labels=[1, 2, 3])).groupby(["w", "q"]).ex.mean().unstack()
    # book: days with position vs not, daily return
    D = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.reset_index(drop=True)
            r1 = b["close"].shift(-1)/b["close"]-1
            reg = (b["regime_trend"] == "rising") & (b["regime_agitation"] == "agitated")
            D.append(pd.DataFrame(dict(w=w, reg=reg, pos=b["postRebalance_current_allocation"], r1=r1)))
    D = pd.concat(D); D = D[D.reg].dropna()
    D["inpos"] = D.pos > 0
    out["next_day_by_inpos"] = D.groupby("inpos").r1.agg(["size", "mean", lambda x: stats.ttest_1samp(x, 0).statistic])
    out["next_day_by_inpos_window"] = D.groupby(["w", "inpos"]).r1.mean().unstack()
    return out
