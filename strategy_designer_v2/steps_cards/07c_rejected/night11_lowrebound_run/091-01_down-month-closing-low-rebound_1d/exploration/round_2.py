def explore(data):
    import numpy as np, pandas as pd
    H=[5,10]
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            ts=pd.to_datetime(b["timestamp"])
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "year":ts.dt.year,"day":ts.dt.floor("D"),"regime":b["regime"]})
            d["ret30"]=c/c.shift(30)-1
            d["ret5p"]=c/c.shift(5)-1
            low=c.rolling(30,min_periods=30).min()
            d["D"]=c/low-1
            for h in H:
                d[f"f{h}"]=c.shift(-h)/c-1
                d[f"g{h}"]=(d["pos"]%h==0)
            rows.append(d)
    A=pd.concat(rows,ignore_index=True)
    for h in H:
        g=A[A[f"g{h}"]]
        A[f"x{h}"]=A[f"f{h}"]-A["coin"].map(g.groupby("coin")[f"f{h}"].mean())
    A=A.dropna(subset=["ret30","D"])
    def ct(s,days):
        s=pd.Series(s.values,index=days.values).dropna()
        if len(s)<5: return (len(s),np.nan,np.nan)
        m=s.mean(); dd=(s-m).groupby(level=0).sum()
        se=np.sqrt((dd**2).sum())/len(s)
        return (len(s),m*100,m/se if se>0 else np.nan)
    def slope(g,x,y):
        g=g.dropna(subset=[x,y])
        X=g[x]-g[x].mean(); Y=g[y]
        b=(X*Y).sum()/(X*X).sum()
        e=Y-Y.mean()-b*X
        dd=(X*e).groupby(g["day"].values).sum()
        se=np.sqrt((dd**2).sum())/(X*X).sum()
        return (len(g),b,b/se)
    out={}
    r=[]
    for h in H:
        for lab,m in [("down",A.ret30<0),("up",A.ret30>=0)]:
            g=A[A[f"g{h}"]&m].copy()
            g["lD"]=np.log1p(g["D"])
            n,b,t=slope(g,"lD",f"x{h}"); r.append([h,lab,"logD",n,b,t])
            n,b,t=slope(g,"ret30",f"x{h}"); r.append([h,lab,"ret30",n,b,t])
    out["slopes"]=pd.DataFrame(r,columns=["h","month","x","n","slope","t"])
    g=A[A["g5"]&(A.ret30<0)].copy()
    g["Dbin"]=pd.cut(g["D"],[-1,1e-9,0.05,0.1,0.2,10])
    g["r30b"]=pd.cut(g["ret30"],[-1,-0.3,-0.15,0])
    r=[]
    for (a,bq),s in g.groupby(["r30b","Dbin"],observed=True):
        n,mu,t=ct(s["x5"],s["day"]); r.append([str(a),str(bq),n,mu,t])
    out["down_h5_ret30_x_D"]=pd.DataFrame(r,columns=["ret30","D","n","mean%","t"])
    far=g[g.D>0.1]
    r=[]
    for k,s in far.groupby("year"):
        n,mu,t=ct(s["x5"],s["day"]); r.append([k,n,mu,t])
    out["down_far_h5_by_year"]=pd.DataFrame(r,columns=["year","n","mean%","t"])
    r=[]
    for k,s in far.groupby("coin"):
        n,mu,t=ct(s["x5"],s["day"]); r.append([k,n,mu,t])
    out["down_far_h5_by_coin"]=pd.DataFrame(r,columns=["coin","n","mean%","t"])
    g2=A[A["g5"]].copy()
    g2["Dbin"]=pd.cut(g2["D"],[-1,1e-9,0.05,0.1,0.2,10])
    r=[]
    for k,s in g2[g2.ret30>=0].groupby("Dbin",observed=True):
        n,mu,t=ct(s["x5"],s["day"]); r.append([str(k),n,mu,t])
    out["up_h5_by_D"]=pd.DataFrame(r,columns=["D","n","mean%","t"])
    far["b5"]=pd.qcut(far["ret5p"],3)
    r=[]
    for k,s in far.groupby("b5",observed=True):
        n,mu,t=ct(s["x5"],s["day"]); r.append([str(k),n,mu,t])
    out["down_far_h5_by_past5"]=pd.DataFrame(r,columns=["ret5p","n","mean%","t"])
    return out
