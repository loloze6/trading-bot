def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            oc = [k for k in b.columns if k.startswith("other_close_")]
            O = b[oc].astype(float)
            lc = np.log(c); lo = np.log(O)
            for L in (7, 14, 30):
                orr = (lo - lo.shift(L)).mean(axis=1, skipna=True)
                b[f"gap{L}"] = (lc - lc.shift(L)) - orr
            b["vol30"] = lc.diff().rolling(30).std()
            b["fwd7"] = c.shift(-7) / c - 1
            b["mfwd7"] = (O.shift(-7) / O - 1).mean(axis=1, skipna=True)
            b["fwd1"] = c.shift(-1) / c - 1
            b["mfwd1"] = (O.shift(-1) / O - 1).mean(axis=1, skipna=True)
            ts = pd.to_datetime(b["timestamp"])
            b["wd"] = ts.dt.weekday; b["yr"] = ts.dt.year
            b["coin"] = coin; b["win"] = w; b["pos"] = np.arange(len(b))
            b["trend"] = b["regime_trend"].astype(str); b["agit"] = b["regime_agitation"].astype(str)
            b["alloc"] = b["postRebalance_current_allocation"].astype(float)
            rows.append(b[["coin","win","pos","timestamp","gap7","gap14","gap30","vol30","fwd7","mfwd7","fwd1","mfwd1","wd","yr","trend","agit","alloc"]])
    D = pd.concat(rows, ignore_index=True)
    D["day"] = pd.to_datetime(D["timestamp"]).dt.floor("D")
    D["rel7"] = D["fwd7"] - D["mfwd7"]
    out = {}
    # weekday, day-grouped: mean over coins per day, then t over days
    A = D.dropna(subset=["fwd1"])
    dd = A.groupby(["day"]).agg(r=("fwd1","mean"), wd=("wd","first"))
    def tt(s): return s.mean()/(s.std()/np.sqrt(len(s))) if len(s)>2 else np.nan
    out["weekday next-day, per day"] = dd.groupby("wd")["r"].agg(["count","mean", tt]).round(5)
    # Tue-Fri minus rest, by trend regime, per (day,trend) mean
    A["late"] = A["wd"].isin([1,3,4]).astype(int)
    dt = A.groupby(["day","trend"]).agg(r=("fwd1","mean"), late=("late","first")).reset_index()
    res=[]
    for tr, x in dt.groupby("trend"):
        a=x[x.late==1].r; bb=x[x.late==0].r
        t,p = stats.ttest_ind(a,bb,equal_var=False)
        res.append({"trend":tr,"n_late":len(a),"late":a.mean(),"rest":bb.mean(),"t":t})
    out["Tue/Thu/Fri minus other days by trend"] = pd.DataFrame(res).round(5)
    res=[]
    dy = A.groupby(["day"]).agg(r=("fwd1","mean"), late=("late","first"), yr=("yr","first")).reset_index()
    for y, x in dy.groupby("yr"):
        a=x[x.late==1].r; bb=x[x.late==0].r
        res.append({"yr":y,"diff":a.mean()-bb.mean(),"t":stats.ttest_ind(a,bb,equal_var=False)[0]})
    out["Tue/Thu/Fri minus rest by year"] = pd.DataFrame(res).round(5)
    # gap7 leader fade relative, all 7 grid offsets, choppy vs others, day-grouped
    def dayt(s, days):
        g = pd.DataFrame({"v": s.values - s.mean(), "d": days.values}).groupby("d")["v"].sum()
        se = np.sqrt((g**2).sum()) / len(s); return s.mean()/se
    res=[]
    for key in ("gap7","gap14","gap30"):
        for tr in ("choppy","rising","falling"):
            for off in range(7):
                G = D[(D.pos % 7 == off) & (D.trend==tr)].dropna(subset=[key,"rel7"])
                if len(G)<50: continue
                z = (G[key]/(G["vol30"]*np.sqrt(int(key[3:])))).clip(-3,3)
                prod = z*G["rel7"]
                res.append({"key":key,"trend":tr,"off":off,"n":len(G),"rho":stats.spearmanr(G[key],G["rel7"])[0],"t_prod":dayt(prod,G["day"])})
    R = pd.DataFrame(res)
    out["gap vs rel7 by trend, across 7 offsets"] = R.groupby(["key","trend"]).agg(n=("n","mean"),rho=("rho","mean"),rho_min=("rho","min"),rho_max=("rho","max"),t_mean=("t_prod","mean")).round(4)
    # choppy gap7 by window halves (offset 0..6 pooled, sign of rho per window)
    C = D[(D.trend=="choppy")].dropna(subset=["gap7","rel7"])
    C = C[C.pos%7==0]
    out["choppy gap7 rho by window"] = C.groupby("win").apply(lambda x: pd.Series({"n":len(x),"rho":stats.spearmanr(x.gap7,x.rel7)[0] if len(x)>8 else np.nan})).round(3)
    # top/bottom quintile of gap7 in choppy, rel7, offset 0
    C["q"]=pd.qcut(C.gap7,5,labels=False)
    out["choppy gap7 quintiles rel7 (offset0)"] = C.groupby("q").apply(lambda x: pd.Series({"n":len(x),"gap":x.gap7.mean(),"rel7":x.rel7.mean(),"fwd7":x.fwd7.mean(),"t":dayt(x.rel7,x.day)})).round(4)
    return out
