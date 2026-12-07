def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    rows = []; allret = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True).copy()
            c = b["close"].astype(float); o=b["open"].astype(float); h=b["high"].astype(float); l=b["low"].astype(float)
            r1 = c.pct_change()
            sd = r1.rolling(20, min_periods=10).std()
            inreg = ((b["regime_trend"] == "falling") & (b["regime_agitation"] == "agitated")).values
            # age of stretch inside window
            age = np.zeros(len(b)); run = 0
            for i in range(len(b)):
                run = run + 1 if inreg[i] else 0
                age[i] = run
            d = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(len(b)), "inreg": inreg, "age": age,
                "alloc": b["postRebalance_current_allocation"].astype(float),
                "fc": b["forecast"].astype(float),
                "nxt": c.shift(-1)/c-1,
                "clv": (c-l)/(h-l).replace(0,np.nan),
                "shadow": (np.minimum(o,c)-l)/c/sd,
                "rngsd": (h-l)/c/sd,
                "r1": r1/sd,
                "dd20": c/c.rolling(20,min_periods=10).max()-1})
            for H in [1,3,5,10]:
                d[f"f{H}"] = c.shift(-H)/c-1
            rows.append(d)
            allret.append(pd.DataFrame({"coin": coin, "r": c.shift(-1)/c-1}).dropna())
    D = pd.concat(rows, ignore_index=True)
    cm = pd.concat(allret).groupby("coin")["r"].mean()
    D["cm"] = D["coin"].map(cm)
    R = D[D["inreg"]].copy()
    R["contrib"] = R["alloc"]*R["nxt"]
    R["exnxt"] = R["nxt"]-R["cm"]
    # regime vs out of regime next-day excess
    O = D[~D["inreg"]].dropna(subset=["nxt"])
    out["next-day excess bps: in regime vs out"] = pd.Series({"in_mean": (R["exnxt"].mean())*1e4, "in_n": R["exnxt"].notna().sum(),
        "out_mean": (O["nxt"]-O["cm"]).mean()*1e4, "out_n": len(O),
        "welch_t": stats.ttest_ind(R["exnxt"].dropna(), (O["nxt"]-O["cm"]), equal_var=False).statistic})
    # by age bins
    R["agebin"] = pd.cut(R["age"], [0,10,20,40,80,400])
    out["by age in window (bins) next-day"] = R.groupby("agebin", observed=True).agg(n=("nxt","size"), ex_bps=("exnxt", lambda x: x.mean()*1e4), contrib=("contrib","sum"), alloc=("alloc","mean"))
    # without w17
    Rx = R[R["win"]!="w17"].dropna(subset=["contrib"])
    out["excl w17"] = pd.Series({"n": len(Rx), "contrib_bps": Rx["contrib"].mean()*1e4, "drift_bps": (Rx["alloc"]*Rx["cm"]).mean()*1e4, "t": stats.ttest_1samp(Rx["contrib"],0).statistic})
    # by coin x window contrib top
    out["coin-window sum contrib"] = R.groupby(["coin","win"]).agg(n=("nxt","size"), contrib=("contrib","sum"), ex_bps=("exnxt", lambda x: x.mean()*1e4)).sort_values("contrib")
    # graded features, grid per horizon, excess
    res = {}
    for H in [1,3,5,10]:
        G = R[(R["pos"] % H == 0)].dropna(subset=[f"f{H}"]).copy()
        G["ex"] = G[f"f{H}"] - G["cm"]*H
        for f in ["clv","shadow","rngsd","r1","dd20","age"]:
            g = G.dropna(subset=[f])
            if len(g) > 20:
                lr = stats.linregress(g[f], g["ex"])
                res[f"H{H} {f}"] = {"n": len(g), "slope": lr.slope, "t": lr.slope/lr.stderr, "mean_ex_%": g["ex"].mean()*100}
    out["grid slopes by horizon"] = pd.DataFrame(res).T
    # dd20 quintiles overlap 5d
    g = R.dropna(subset=["dd20","f5"]).copy(); g["ex5"]=g["f5"]-g["cm"]*5
    g["q"]=pd.qcut(g["dd20"],5,labels=False,duplicates="drop")
    out["dd20 quintiles 5d ex %"] = g.groupby("q").agg(n=("ex5","size"), dd=("dd20","mean"), ex5=("ex5", lambda x: x.mean()*100))
    g["qc"]=pd.qcut(g["clv"],5,labels=False,duplicates="drop")
    out["clv quintiles 5d ex %"] = g.groupby("qc").agg(n=("ex5","size"), clv=("clv","mean"), ex5=("ex5", lambda x: x.mean()*100))
    return out
