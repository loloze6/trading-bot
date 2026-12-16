def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H = [1, 3, 5]
    rows = []; drift = {}
    for coin, wins in data["bars"].items():
        allr = {h: [] for h in H}
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); v = b["volume"].astype(float); n = len(b)
            for h in H:
                idx = np.arange(0, n - h, h)
                allr[h] += list(c.values[idx + h] / c.values[idx] - 1)
            ret1 = c.pct_change()
            up = (ret1 > 0).astype(float); dn = (ret1 < 0).astype(float)
            df = pd.DataFrame({"coin": coin, "win": w, "pos": np.arange(n), "ts": b["timestamp"], "ret1": ret1,
                               "vr": v / v.shift(1).rolling(20).mean(),
                               "us5": (v*up).rolling(5).sum()/v.rolling(5).sum(),
                               "us10": (v*up).rolling(10).sum()/v.rolling(10).sum(),
                               "us20": (v*up).rolling(20).sum()/v.rolling(20).sum(),
                               "upcnt10": up.rolling(10).mean(),
                               "ret10": c/c.shift(10)-1,
                               "rc": (b["regime_trend"]=="rising")&(b["regime_agitation"]=="calm"),
                               "year": pd.to_datetime(b["timestamp"]).dt.year})
            for h in H: df[f"f{h}"] = c.shift(-h)/c - 1
            rows.append(df)
        drift[coin] = {h: np.mean(allr[h]) for h in H}
    D = pd.concat(rows, ignore_index=True)
    for h in H: D[f"u{h}"] = D[f"f{h}"] - D["coin"].map({k: v[h] for k, v in drift.items()})
    D["day"] = pd.to_datetime(D["ts"]).dt.floor("D")
    D["uvr"] = np.where(D.ret1 > 0, D.vr, 0.0)
    R = D[D["rc"]].copy()
    def tday(s, days):
        n = len(s); m = s.mean()
        dev = pd.Series((s-m).values).groupby(days.values).sum(); G = len(dev)
        se = np.sqrt((dev**2).sum()*G/(G-1))/n
        return round(m*100,3), round(m/se,2), n, G
    out = {}; res = []
    for h in H:
        g = R[R.pos % h == 0].dropna(subset=[f"u{h}","us10","us20","us5","vr","ret10"])
        for x in ["us5","us10","us20"]:
            for q, sub in g.groupby(pd.qcut(g[x], 3, labels=["low","mid","high"])):
                res.append((h, x+" "+q, *tday(sub[f"u{h}"], sub["day"])))
        # partial: us10 residual on ret10 and upcnt10
        X = np.column_stack([np.ones(len(g)), g.ret10, g.upcnt10])
        beta = np.linalg.lstsq(X, g.us10.values, rcond=None)[0]
        g = g.assign(res10=g.us10.values - X@beta)
        for q, sub in g.groupby(pd.qcut(g["res10"], 3, labels=["low","mid","high"])):
            res.append((h, "us10 resid "+q, *tday(sub[f"u{h}"], sub["day"])))
        upd = g[g.ret1 > 0]
        for q, sub in upd.groupby(pd.qcut(upd["vr"], 3, labels=["low","mid","high"])):
            res.append((h, "upday vr "+q, *tday(sub[f"u{h}"], sub["day"])))
    out["groups"] = pd.DataFrame(res, columns=["h","group","mean%","t","n","days"])
    g = R[R.pos % 3 == 0].dropna(subset=["u3","us10","vr"])
    g["hi"] = g.us10 > g.us10.median()
    out["u3 by coin, us10 high minus low"] = g.groupby(["coin","hi"])["u3"].mean().unstack()
    out["u3 by year, us10 high minus low"] = g.groupby(["year","hi"])["u3"].mean().unstack()
    w = g.win.str[1:].astype(int)
    g["half"] = np.where(w <= 9, "w1-9", "w10-18")
    out["u3 by window half, us10"] = g.groupby(["half","hi"])["u3"].agg(["mean","count"])
    g1 = R[R.pos % 1 == 0].dropna(subset=["u1","us10"]); g1 = g1.assign(hi=g1.us10 > g1.us10.median())
    out["u1 by year us10"] = g1.groupby(["year","hi"])["u1"].mean().unstack()
    out["u1 by coin us10"] = g1.groupby(["coin","hi"])["u1"].mean().unstack()
    return out
