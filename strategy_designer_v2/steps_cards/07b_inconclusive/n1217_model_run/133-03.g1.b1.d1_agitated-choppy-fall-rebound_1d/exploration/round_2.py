def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b["close"].astype(float).values
            allr.append(c[1:]/c[:-1]-1)
        mu = np.nanmean(np.concatenate(allr))
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            r = c/c.shift(1)-1
            sd60 = r.rolling(60, min_periods=20).std()
            ts = pd.to_datetime(b["timestamp"])
            rows.append(pd.DataFrame({"coin": coin, "win": w, "day": ts.dt.floor("D"),
                "r": r, "fall": (-r/sd60).clip(lower=0), "fc": b["forecast"].astype(float),
                "raw": pd.to_numeric(b.get("debug_info.components.scaled_fall.last_history_value"), errors="coerce"),
                "trend": b["regime_trend"], "agit": b["regime_agitation"],
                "e1": c.shift(-1)/c-1-mu, "alloc": b["postRebalance_current_allocation"].astype(float)}))
    d = pd.concat(rows, ignore_index=True)
    def cl_slope(g, x):
        g = g.dropna(subset=[x, "e1"])
        X = np.column_stack([np.ones(len(g)), g[x].values]); y = g["e1"].values
        XtX = np.linalg.inv(X.T@X); b = XtX@X.T@y; u = y - X@b
        S = np.zeros((2,2))
        for _, idx in g.groupby("day").indices.items():
            s = X[idx].T@u[idx]; S += np.outer(s, s)
        G = g["day"].nunique(); n = len(g)
        V = XtX@S@XtX * G/(G-1)*(n-1)/(n-2)
        return {"n": n, "days": G, "slope": b[1], "t": b[1]/np.sqrt(V[1,1])}
    out = {}
    ca = d[(d.trend=="choppy")&(d.agit=="agitated")]
    cad = ca[ca.r < 0]
    out["ca_down: slope on forecast vs on raw fall"] = pd.DataFrame({
        "forecast": cl_slope(cad, "fc"), "fall_z": cl_slope(cad, "fall"), "alloc": cl_slope(cad, "alloc")}).T
    out["corr forecast vs fall_z (ca down)"] = float(cad[["fc","fall"]].corr().iloc[0,1])
    out["forecast by fall_z quintile"] = cad.assign(q=pd.qcut(cad.fall, 5, labels=False)).groupby("q").agg(
        fall=("fall","mean"), fc=("fc","mean"), fc_sd=("fc","std"), e1=("e1","mean"), n=("e1","size"))
    ag = d[(d.agit=="agitated") & (d.r < 0)]
    out["agitated any trend: slope on fall_z"] = pd.DataFrame({t: cl_slope(ag[ag.trend==t], "fall") for t in ["choppy","falling","rising"]} | {"all": cl_slope(ag, "fall")}).T
    q = ag.assign(q=pd.qcut(ag.fall, 5, labels=False))
    out["agitated down by fall quintile"] = q.groupby("q").agg(fall=("fall","mean"), n=("e1","size"), e1=("e1","mean"),
        t=("e1", lambda x: x.mean()/(x.std()/np.sqrt(len(x)))))
    out["ca_down by window halves"] = cad.assign(h=np.where(cad.win.str[1:].astype(int)<=9,"w1-9","w10-18")).groupby("h").apply(lambda g: pd.Series(cl_slope(g,"fall")))
    return out
