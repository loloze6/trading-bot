def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            if len(b) < 60: continue
            o,h,l,c,v = [b[k].astype(float).values for k in ["open","high","low","close","volume"]]
            n = len(b)
            ts = pd.to_datetime(b["timestamp"])
            pl = pd.Series(l).shift(1).rolling(6).min().values
            ph = pd.Series(h).shift(1).rolling(6).max().values
            vm = pd.Series(v).shift(1).rolling(30).mean().values
            r1 = np.full(n, np.nan); r1[1:] = c[1:]/c[:-1]-1
            sd = pd.Series(r1).rolling(180).std().values
            d = {"coin":coin,"win":w,"wn":int(w[1:]),"pos":np.arange(n),"day":ts.dt.floor("D").values,
                 "hibrk":(h>ph)&(c>ph),"hisw":(h>ph)&(c<=ph),"lowsw":(l<pl)&(c>=pl),"lowbrk":(l<pl)&(c<pl),
                 "hbeyond":(c-ph)/c/sd, "hreach":(h-ph)/c/sd, "vr":v/vm, "sd":sd,
                 "trend":b["regime_trend"].astype(str).values,"ag":b["regime_agitation"].astype(str).values}
            for H in (3,6,12):
                f = np.full(n,np.nan); f[:n-H] = c[H:]/c[:n-H]-1; d["f%d"%H]=f
            rows.append(pd.DataFrame(d))
    A = pd.concat(rows, ignore_index=True)
    out = {}
    def prep(H):
        g = A[(A.pos % H == 0)&A["f%d"%H].notna()]
        dr = g.groupby("coin")["f%d"%H].mean(); us = g.groupby("coin")["f%d"%H].std()
        X = A[A["f%d"%H].notna()].copy()
        X["ex"] = X["f%d"%H]-X.coin.map(dr); X["str"]=X.ex/X.coin.map(us); X["cell"]=X.pos//H
        return X
    def stat(S):
        S = S.sort_values("pos").groupby(["coin","win","cell"]).head(1)
        x = S.ex
        if len(x)<30: return pd.Series({"n":len(x)})
        m=x.mean(); dd=(x-m).groupby(S.day).sum()
        return pd.Series({"n":len(x),"mean%":100*m,"t":m/(np.sqrt((dd**2).sum())/len(x)),"str":S["str"].mean()})
    def slope(S,col):
        S = S.sort_values("pos").groupby(["coin","win","cell"]).head(1)
        S = S[np.isfinite(S[col])&S.ex.notna()]
        x = S[col].values; y=S.ex.values
        X = np.column_stack([np.ones(len(x)),x]); XtX=np.linalg.inv(X.T@X); bta=XtX@X.T@y
        e=y-X@bta; G=pd.DataFrame(X*e[:,None]).groupby(S.day.values).sum().values
        V=XtX@(G.T@G)@XtX
        return pd.Series({"n":len(x),"slope":bta[1],"t":bta[1]/np.sqrt(V[1,1])})
    hz = {}
    for H in (3,6,12):
        X = prep(H)
        for k in ["hibrk","hisw","lowsw","lowbrk"]:
            hz[(k,H)] = stat(X[X[k]])
    out["types_by_horizon"] = pd.DataFrame(hz).T
    X = prep(6)
    B = X[X.hibrk].copy()
    for col in ["hbeyond","hreach","vr"]:
        B["q"]=pd.qcut(B[col].rank(method="first"),5,labels=False)
        out["hibrk6_by_"+col]=pd.DataFrame({q:stat(B[B.q==q]) for q in range(5)}).T
    out["hibrk6_slopes"]=pd.DataFrame({c:slope(B,c) for c in ["hbeyond","hreach","vr"]}).T
    B["half"]=np.where(B.wn<=9,"w1-9","w10-18")
    out["hibrk6_by_half"]=pd.DataFrame({h:stat(B[B.half==h]) for h in ["w1-9","w10-18"]}).T
    out["hibrk6_by_coin"]=pd.DataFrame({c:stat(B[B.coin==c]) for c in B.coin.unique()}).T
    out["hibrk6_by_trend"]=pd.DataFrame({t:stat(B[B.trend==t]) for t in B.trend.unique()}).T
    out["hibrk6_by_ag"]=pd.DataFrame({t:stat(B[B.ag==t]) for t in B.ag.unique()}).T
    # all bars, graded by breakout beyond prior 24h high (signed close position vs prior range)
    X3 = prep(3)
    L = X3[X3.lowsw].copy()
    L["half"]=np.where(L.wn<=9,"w1-9","w10-18")
    out["lowsw3_by_half"]=pd.DataFrame({h:stat(L[L.half==h]) for h in ["w1-9","w10-18"]}).T
    out["lowsw3_rising_by_ag"]=pd.DataFrame({a:stat(L[(L.trend=="rising")&(L.ag==a)]) for a in L.ag.unique()}).T
    return out
