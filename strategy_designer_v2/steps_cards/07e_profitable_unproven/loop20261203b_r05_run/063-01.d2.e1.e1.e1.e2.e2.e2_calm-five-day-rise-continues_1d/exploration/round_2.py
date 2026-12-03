def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    bars = data["bars"]
    def cl_t(x, y, day):
        X = np.column_stack([np.ones(len(x)), x])
        beta = np.linalg.lstsq(X, y, rcond=None)[0]
        e = y - X @ beta
        XtX = np.linalg.inv(X.T @ X)
        meat = np.zeros((2,2))
        for d in np.unique(day):
            m = day == d
            s = X[m].T @ e[m]
            meat += np.outer(s, s)
        G = len(np.unique(day)); n = len(y)
        V = XtX @ meat @ XtX * G/(G-1)*(n-1)/(n-2)
        return beta[1], beta[1]/np.sqrt(V[1,1]), G
    rows = []
    for L in [5, 10, 20]:
        for h in [5, 10]:
            cases = []
            for c in bars:
                allr = []
                for w, b in bars[c].items():
                    cl = b["close"].values
                    idx = np.arange(0, len(cl)-h, h)
                    allr += list(cl[idx+h]/cl[idx]-1)
                dr = np.mean(allr)
                for w, b in bars[c].items():
                    cl = pd.Series(b["close"].values)
                    sd = cl.pct_change().rolling(20).std()
                    sig = (cl/cl.shift(L)-1)/(sd*np.sqrt(L))
                    reg = ((b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm")).values
                    ts = pd.to_datetime(b["timestamp"]).dt.floor("D").values
                    yr = pd.to_datetime(b["timestamp"]).dt.year.values
                    v = cl.values
                    for i in np.arange(0, len(v)-h, h):
                        if reg[i] and not np.isnan(sig.iloc[i]):
                            cases.append((sig.iloc[i], v[i+h]/v[i]-1-dr, ts[i], yr[i], c))
            C = pd.DataFrame(cases, columns=["x","y","day","year","coin"])
            dayc = pd.factorize(C["day"])[0]
            s, t, G = cl_t(C["x"].values, C["y"].values, dayc)
            q = pd.qcut(C["x"], 4, labels=False)
            r = {"L": L, "h": h, "n": len(C), "days": G, "slope": s, "t_cl": t}
            for k in range(4):
                r[f"q{k+1}_excess_%"] = C["y"][q==k].mean()*100
            r["q4_minus_q1_t"] = stats.ttest_ind(C["y"][q==3], C["y"][q==0], equal_var=False).statistic
            pos = C[C["x"]>0]
            s2, t2, G2 = cl_t(pos["x"].values, pos["y"].values, pd.factorize(pos["day"])[0])
            r["slope_pos_only_t"] = t2
            rows.append(r)
            if L == 10 and h == 10:
                out["L10 h10 by year: n, mean excess %, corr"] = C.groupby("year").apply(lambda g: pd.Series({"n": len(g), "excess_%": g["y"].mean()*100, "corr": g[["x","y"]].corr().iloc[0,1] if len(g)>3 else np.nan}))
                out["L10 h10 by coin"] = C.groupby("coin").apply(lambda g: pd.Series({"n": len(g), "excess_%": g["y"].mean()*100, "corr": g[["x","y"]].corr().iloc[0,1] if len(g)>3 else np.nan}))
            if L == 5 and h == 5:
                out["L5 h5 by year"] = C.groupby("year").apply(lambda g: pd.Series({"n": len(g), "excess_%": g["y"].mean()*100, "corr": g[["x","y"]].corr().iloc[0,1] if len(g)>3 else np.nan}))
    out["past length x horizon (rising calm, day-clustered)"] = pd.DataFrame(rows).set_index(["L","h"])
    # book without top days
    D = []
    for c in bars:
        for w, b in bars[c].items():
            b = b.copy(); b["day"] = pd.to_datetime(b["timestamp"]).dt.floor("D")
            d = b.groupby("day").last()
            d["bn"] = d["postRebalance_total_value"].shift(-1)/d["postRebalance_total_value"]-1
            d["inreg"] = (d["regime_trend"]=="rising")&(d["regime_agitation"]=="calm")
            D.append(d[d["inreg"]][["bn"]].dropna().assign(coin=c))
    D = pd.concat(D)
    daily = D.groupby(level=0)["bn"].mean().sort_values(ascending=False)
    sh = lambda x: x.mean()/x.std()*np.sqrt(365)
    out["book daily sharpe, dropping top days"] = pd.Series({"all": sh(daily), "n days": len(daily), "drop top5": sh(daily.iloc[5:]), "drop top10": sh(daily.iloc[10:]), "drop top20": sh(daily.iloc[20:])})
    return out
