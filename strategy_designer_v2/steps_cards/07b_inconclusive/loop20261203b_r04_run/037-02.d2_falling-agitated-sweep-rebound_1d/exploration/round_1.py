def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    allret = {}
    for coin, wins in data["bars"].items():
        rs = []
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float)
            rs.append((c.shift(-1)/c - 1).dropna())
        allret[coin] = pd.concat(rs).mean() if rs else np.nan
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b["close"].astype(float); h = b["high"].astype(float); l = b["low"].astype(float)
            pc = c.shift(1)
            ret = c/pc - 1
            fall = (-ret).clip(lower=0)*100
            rng = (h-l)/pc*100
            exc = (rng - fall)
            rngrel = (h-l)/c
            rngratio = rngrel / rngrel.shift(1).rolling(20, min_periods=10).mean()
            closepos = (c-l)/(h-l)
            fwd1 = c.shift(-1)/c - 1
            fwd2 = c.shift(-2)/c - 1
            fwd3 = c.shift(-3)/c - 1
            inreg = (b["regime_trend"]=="falling") & (b["regime_agitation"]=="agitated")
            df = pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),"fc":b["forecast"].astype(float),
                "fall":fall,"exc":exc,"prod":fall*exc.clip(lower=0),"rngratio":rngratio,"closepos":closepos,
                "fwd1":fwd1,"fwd2":fwd2,"fwd3":fwd3,"inreg":inreg,"down":ret<0,
                "year":pd.to_datetime(b["timestamp"]).dt.year,"dayid":pd.to_datetime(b["timestamp"]).dt.floor("D")})
            df["x1"] = df["fwd1"] - allret[coin]
            df["x2"] = df["fwd2"] - 2*allret[coin]
            df["x3"] = df["fwd3"] - 3*allret[coin]
            rows.append(df)
    d = pd.concat(rows)
    r = d[d.inreg & d.down].dropna(subset=["x1"])
    def tday(s, col):
        g = s.groupby("dayid")[col].sum()
        n = len(g)
        m = s[col].mean()
        t = s.groupby("dayid")[col].apply(lambda v: (v - m).sum())
        se = np.sqrt((t**2).sum())/len(s)
        return pd.Series({"n":len(s),"days":n,"mean%":m*100,"t":m/se if se>0 else np.nan})
    out = {}
    out["all down in regime"] = tday(r,"x1")
    out["fc>0"] = tday(r[r.fc>0],"x1")
    res = []
    for col in ["fall","exc","prod","rngratio","closepos","fc"]:
        q = r.dropna(subset=[col]).copy()
        q["qq"] = pd.qcut(q[col].rank(method="first"), 4, labels=False)
        for k, g in q.groupby("qq"):
            s = tday(g,"x1"); s["var"]=col; s["q"]=k; s["med"]=g[col].median(); res.append(s)
    out["quartiles x1"] = pd.DataFrame(res)[["var","q","med","n","mean%","t"]]
    out["by coin"] = r.groupby("coin").apply(lambda g: tday(g,"x1"))
    out["by year"] = r.groupby("year").apply(lambda g: tday(g,"x1"))
    # spearman
    sp = {}
    for col in ["fall","exc","prod","rngratio","closepos"]:
        q = r.dropna(subset=[col]); sp[col] = stats.spearmanr(q[col], q["x1"])[0]
    out["spearman x1"] = pd.Series(sp)
    # horizons 2,3 on grids
    hz = []
    for h in [2,3]:
        q = r[(r.pos % h)==0].dropna(subset=[f"x{h}"])
        s = tday(q, f"x{h}"); s["h"]=h; hz.append(s)
        qq = q[q.fall > q.fall.median()]
        s = tday(qq, f"x{h}"); s["h"]=f"{h} bigfall"; hz.append(s)
    out["horizons"] = pd.DataFrame(hz)
    # outside regime comparison
    o = d[(~d.inreg) & d.down].dropna(subset=["x1"])
    out["down outside regime"] = tday(o,"x1")
    # big fall x wide rangeratio 2x2
    q = r.dropna(subset=["rngratio"]).copy()
    q["bigfall"] = q.fall > q.fall.median(); q["wide"] = q.rngratio > q.rngratio.median()
    out["2x2 bigfall wide"] = q.groupby(["bigfall","wide"]).apply(lambda g: tday(g,"x1"))
    return out
