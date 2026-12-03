def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    allret = {}
    for coin, wins in data["bars"].items():
        rs = []
        for w, b in wins.items():
            c = b["close"].astype(float).reset_index(drop=True)
            rs.append((c.shift(-1)/c - 1).dropna())
        allret[coin] = pd.concat(rs).mean()
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            pc = c.shift(1); ret = c/pc - 1
            fall = (-ret).clip(lower=0)*100
            rng = (h-l)/pc
            rr = rng / rng.shift(1).rolling(20, min_periods=10).mean()
            fwd1 = c.shift(-1)/c - 1; fwd2 = c.shift(-2)/c - 1
            inreg = (b["regime_trend"]=="falling") & (b["regime_agitation"]=="agitated")
            df = pd.DataFrame({"coin":coin,"pos":np.arange(len(b)),"fall":fall,"rr":rr,
                "x1":fwd1-allret[coin],"x2":fwd2-2*allret[coin],"inreg":inreg,"down":ret<0,
                "dayid":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                "fc":b["forecast"].astype(float)})
            rows.append(df)
    d = pd.concat(rows)
    def tday(s, col):
        s = s.dropna(subset=[col]); m = s[col].mean()
        t = s.groupby("dayid")[col].apply(lambda v: (v-m).sum())
        se = np.sqrt((t**2).sum())/len(s)
        return pd.Series({"n":len(s),"days":s.dayid.nunique(),"mean%":m*100,"t":m/se if se>0 else np.nan})
    r = d[d.inreg & d.down].dropna(subset=["x1"]).copy()
    out = {}
    r["fxr"] = r.fall * r.rr
    res = []
    for col in ["fall","rr","fxr"]:
        q = r.dropna(subset=[col]).copy()
        q["qq"] = pd.qcut(q[col].rank(method="first"), 3, labels=False)
        for k, g in q.groupby("qq"):
            s = tday(g,"x1"); s["var"]=col; s["q"]=k; res.append(s)
    out["terciles x1"] = pd.DataFrame(res)
    # within big falls, width tercile
    big = r[r.fall > r.fall.median()].dropna(subset=["rr"]).copy()
    big["qq"] = pd.qcut(big.rr.rank(method="first"), 3, labels=False)
    out["big falls by width tercile"] = big.groupby("qq").apply(lambda g: tday(g,"x1"))
    # fall-weighted mean excess, and fxr-weighted
    for col in ["fall","fxr"]:
        q = r.dropna(subset=[col]); wgt = q[col]
        m = (wgt*q.x1).sum()/wgt.sum()
        dev = (wgt*(q.x1-m)).groupby(q.dayid).sum()
        se = np.sqrt((dev**2).sum())/wgt.sum()
        out[f"{col}-weighted x1"] = pd.Series({"mean%":m*100,"t":m/se,"n":len(q)})
    out["spearman fall x1 by coin"] = r.groupby("coin").apply(lambda g: stats.spearmanr(g.fall,g.x1)[0])
    out["big falls by coin"] = r[r.fall > r.fall.median()].groupby("coin").apply(lambda g: tday(g,"x1"))
    # outside regime: big falls
    o = d[(~d.inreg) & d.down].dropna(subset=["x1"])
    out["outside regime big falls (>3.3%)"] = tday(o[o.fall>3.27],"x1")
    out["in regime fall>3.27%"] = tday(r[r.fall>3.27],"x1")
    return out
