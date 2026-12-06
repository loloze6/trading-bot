def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        allr=[]
        for w,b in ws.items():
            c=b["close"].values; allr+=list(c[1:]/c[:-1]-1)
        drift=np.mean(allr)
        for w,b in ws.items():
            b=b.reset_index(drop=True); c=b["close"]
            r1=c/c.shift(1)-1; r3=c/c.shift(3)-1; r2p=c.shift(1)/c.shift(3)-1
            sd=r1.rolling(60,min_periods=20).std()
            f1=c.shift(-1)/c-1-drift
            f2=c.shift(-2)/c-1-2*drift
            reg=(b["regime_trend"]=="falling")&(b["regime_agitation"]=="agitated")
            d=pd.DataFrame({"coin":coin,"win":w,"reg":reg,"fc":b["forecast"],"r1":r1,"r3":r3,"r2p":r2p,"sd":sd,"f1":f1,"f2":f2,
                            "year":pd.to_datetime(b["timestamp"]).dt.year,"day":pd.to_datetime(b["timestamp"]).dt.floor("D"),
                            "alloc":b["postRebalance_current_allocation"]})
            rows.append(d)
    df=pd.concat(rows,ignore_index=True)
    out={}
    R=df[df.reg]
    out["counts"]=pd.Series({"reg_bars":len(R),"fc_pos":int((R.fc>0).sum()),"down_days":int((R.r1<0).sum()),"sd_na":int(R.sd.isna().sum())})
    # replicate step5 on explore half with recorded forecast
    P=R[(R.fc>0)&R.f1.notna()]
    def clslope(s,x,y):
        X=np.column_stack([np.ones(len(s)),s[x].values]); Y=s[y].values
        b=np.linalg.lstsq(X,Y,rcond=None)[0]; e=Y-X@b
        XtXi=np.linalg.inv(X.T@X); meat=np.zeros((2,2))
        for _,idx in s.groupby("day").indices.items():
            g=X[idx].T@e[idx]; meat+=np.outer(g,g)
        V=XtXi@meat@XtXi; return b[1],b[1]/np.sqrt(V[1,1]),len(s),s.day.nunique()
    res=[]
    for name,s in [("all_fc>0",P)]+[(f"win_{w}",g) for w,g in P.groupby("win")]+[(f"coin_{c}",g) for c,g in P.groupby("coin")]+[(f"yr_{y}",g) for y,g in P.groupby("year")]:
        if len(s)<8: continue
        sl,t,n,nd=clslope(s,"fc","f1")
        res.append({"set":name,"slope":sl,"t":t,"n":n,"days":nd,"mean_f1":s.f1.mean(),"mean_fc":s.fc.mean()})
    out["fc_slope"]=pd.DataFrame(res)
    # raw fall size (percent) and in sd units
    D=R[(R.r1<0)&R.f1.notna()].copy(); D["fall"]=-D.r1; D["zf"]=-D.r1/D.sd
    res=[]
    for x in ["fall","zf"]:
        s=D[D[x].notna()]
        for y in ["f1","f2"]:
            sl,t,n,nd=clslope(s[s[y].notna()],x,y); res.append({"x":x,"y":y,"slope":sl,"t":t,"n":n})
    # winsorized
    s=D.copy(); s["f1w"]=s.f1.clip(s.f1.quantile(.05),s.f1.quantile(.95))
    sl,t,n,nd=clslope(s,"fall","f1w"); res.append({"x":"fall","y":"f1_wins","slope":sl,"t":t,"n":n})
    out["down_slopes"]=pd.DataFrame(res)
    D["q"]=pd.qcut(D.fall,4,labels=["q1small","q2","q3","q4big"])
    out["down_quart"]=D.groupby("q",observed=True).agg(n=("f1","size"),fall=("fall","mean"),f1=("f1","mean"),f1_med=("f1","median"),f2=("f2","mean"))
    # does prior 2-day move add? down days: f1 on fall and r2p
    s=D[D.r2p.notna()]
    X=np.column_stack([np.ones(len(s)),s.fall,s.r2p]); b,_,_,_=np.linalg.lstsq(X,s.f1.values,rcond=None)
    e=s.f1.values-X@b; V=np.linalg.inv(X.T@X)*e.var(ddof=3)
    out["multi_fall_r2p"]=pd.Series({"b_fall":b[1],"t_fall":b[1]/np.sqrt(V[1,1]),"b_r2p":b[2],"t_r2p":b[2]/np.sqrt(V[2,2]),"n":len(s)})
    # 3-day fall graded
    T=R[(R.r3<0)&R.f1.notna()].copy(); T["fall3"]=-T.r3
    T["q"]=pd.qcut(T.fall3,4,labels=["q1","q2","q3","q4"])
    out["fall3_quart"]=T.groupby("q",observed=True).agg(n=("f1","size"),fall3=("fall3","mean"),f1=("f1","mean"),f2=("f2","mean"))
    sl,t,n,nd=clslope(T,"fall3","f1"); out["fall3_slope"]=pd.Series({"slope":sl,"t":t,"n":n,"days":nd})
    # book daily by window
    bk=[]
    for coin,ws in data["days"].items():
        for w,d in ws.items():
            bk.append(pd.DataFrame({"win":w,"br":d["book_return"]}))
    bk=pd.concat(bk)
    out["book_by_win"]=bk.groupby("win").br.agg(["mean","count"])
    return out
