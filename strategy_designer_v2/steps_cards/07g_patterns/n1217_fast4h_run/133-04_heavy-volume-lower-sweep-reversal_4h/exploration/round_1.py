def explore(data):
    import numpy as np, pandas as pd
    H = 3
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            if len(b) < 40: continue
            o,h,l,c,v = [b[k].astype(float).values for k in ["open","high","low","close","volume"]]
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            pl = pd.Series(l).shift(1).rolling(6).min().values
            ph = pd.Series(h).shift(1).rolling(6).max().values
            vm = pd.Series(v).shift(1).rolling(30).mean().values
            rng = (h - l)
            fwd = np.full(n, np.nan); fwd[:n-H] = c[H:]/c[:n-H]-1
            r1 = np.full(n, np.nan); r1[1:] = c[1:]/c[:-1]-1
            vol30 = pd.Series(r1).rolling(180).std().values
            ret6 = np.full(n, np.nan); ret6[6:] = c[6:]/c[:-6]-1
            df = pd.DataFrame({"coin":coin,"win":w,"pos":np.arange(n),"day":ts.dt.floor("D").values,
                "hour":ts.dt.hour.values,"wd":ts.dt.weekday.values,"fwd":fwd,
                "lowsw": (l<pl)&(c>=pl), "lowbrk": (l<pl)&(c<pl),
                "hisw": (h>ph)&(c<=ph), "hibrk": (h>ph)&(c>ph),
                "ldepth": (pl-l)/c, "lclose": (c-pl)/c, "hdepth": (h-ph)/c, "hclose": (ph-c)/c,
                "vr": v/vm, "r1": r1, "z1": r1/vol30, "ret6": ret6, "volz": vol30,
                "clpos": np.where(rng>0,(c-l)/rng,np.nan),
                "trend": b["regime_trend"].values, "ag": b["regime_agitation"].values})
            rows.append(df)
    A = pd.concat(rows, ignore_index=True)
    A = A[A.fwd.notna()]
    A["cell"] = A.pos//H
    grid = A[A.pos % H == 0]
    drift = grid.groupby("coin").fwd.mean()
    usual = grid.groupby("coin").fwd.std()
    A["ex"] = A.fwd - A.coin.map(drift)
    A["str"] = A.ex / A.coin.map(usual)
    def stat(S, sign=1):
        S = S.sort_values("pos").groupby(["coin","win","cell"]).head(1)
        x = sign*S["ex"]
        if len(x) < 30: return pd.Series({"n":len(x)})
        m = x.mean(); d = (x-m).groupby(S["day"]).sum()
        t = m/ (np.sqrt((d**2).sum())/len(x))
        return pd.Series({"n":len(x),"days":S.day.nunique(),"mean%":100*m,"t":t,"str":(sign*S["str"]).mean()})
    out = {}
    out["base_types"] = pd.DataFrame({k: stat(A[A[k]]) for k in ["lowsw","lowbrk","hisw","hibrk"]}).T
    L = A[A.lowsw].copy()
    for col in ["ldepth","lclose","vr","clpos"]:
        L["q"] = pd.qcut(L[col].rank(method="first"),5,labels=False)
        out["lowsw_by_"+col] = pd.DataFrame({q: stat(L[L.q==q]) for q in range(5)}).T
    Hh = A[A.hisw].copy()
    for col in ["hdepth","hclose","vr"]:
        Hh["q"] = pd.qcut(Hh[col].rank(method="first"),5,labels=False)
        out["hisw_by_"+col] = pd.DataFrame({q: stat(Hh[Hh.q==q]) for q in range(5)}).T
    A["reg"] = A.trend.astype(str)+" "+A.ag.astype(str)
    out["lowsw_by_regime"] = pd.DataFrame({r: stat(L.assign(reg=L.trend.astype(str)+" "+L.ag.astype(str)).query("reg==@r")) for r in A.reg.unique()}).T
    out["hisw_by_regime"] = pd.DataFrame({r: stat(Hh.assign(reg=Hh.trend.astype(str)+" "+Hh.ag.astype(str)).query("reg==@r")) for r in A.reg.unique()}).T
    A2 = A[A.z1.notna()].copy()
    A2["q"] = pd.cut(A2.z1,[-99,-3,-2,-1,0,1,2,3,99],labels=False)
    out["all_by_1bar_z"] = pd.DataFrame({q: stat(A2[A2.q==q]) for q in range(8)}).T
    out["all_by_hour"] = pd.DataFrame({hr: stat(A[A.hour==hr]) for hr in sorted(A.hour.unique())}).T
    out["all_by_wd"] = pd.DataFrame({d: stat(A[A.wd==d]) for d in range(7)}).T
    out["all_by_regime"] = pd.DataFrame({r: stat(A[A.reg==r]) for r in A.reg.unique()}).T
    return out
