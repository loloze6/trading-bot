def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    out={}
    frames=[]
    for coin, ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change()
            d=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b)),
                "r28":c/c.shift(28)-1,
                "er":(c-c.shift(28)).abs()/c.diff().abs().rolling(28).sum(),
                "vol":r1.rolling(28).std(),
                "trend":b["regime_trend"].astype(str),"agit":b["regime_agitation"].astype(str),
                "day":pd.to_datetime(b["timestamp"]).dt.floor("D")})
            for H in [7,14,28]:
                d[f"f{H}"]=c.shift(-H)/c-1
            frames.append(d)
    D=pd.concat(frames,ignore_index=True)
    # coin mean H-return on own grid, all windows
    for H in [7,14,28]:
        m=D[D.pos%H==0].groupby("coin")[f"f{H}"].mean()
        sd=D[D.pos%H==0].groupby("coin")[f"f{H}"].std()
        D[f"x{H}"]=(D[f"f{H}"]-D.coin.map(m))/D.coin.map(sd)
    def clt(df,y,x=None):
        df=df.dropna(subset=[y]+([x] if x else []))
        if len(df)<15: return {"n":len(df)}
        if x is None:
            g=df.groupby("day")[y].apply(lambda s:(s-df[y].mean()).sum())
            se=np.sqrt((g**2).sum())/len(df); return {"n":len(df),"days":df.day.nunique(),"mean":df[y].mean(),"t":df[y].mean()/se}
        X=df[x]-df[x].mean(); b=(X*df[y]).sum()/(X**2).sum(); e=df[y]-df[y].mean()-b*X
        g=(X*e).groupby(df.day).sum(); se=np.sqrt((g**2).sum())/(X**2).sum()
        return {"n":len(df),"days":df.day.nunique(),"slope":b,"t":b/se}
    # signed smooth-fall signal in choppy: s = -r28*er on falls, 0 else; graded slope on downside cases
    D["dsig"]=np.where(D.r28<0,-D.r28*D.er,np.nan)
    res={}
    for H in [7,14,28]:
        for tr in ["choppy","rising","falling"]:
            G=D[(D.pos%H==0)&(D.trend==tr)]
            r=clt(G,f"x{H}","dsig"); res[(tr,H,"slope down sig")]=r
            r=clt(G[G.r28<0],f"x{H}"); res[(tr,H,"mean down")]=r
    out["down-move continuation (strength units)"]=pd.DataFrame(res).T.round(4)
    # robustness over grid offsets, choppy, H=14
    rows={}
    for off in range(0,14,2):
        G=D[((D.pos-off)%14==0)&(D.pos>=off)&(D.trend=="choppy")]
        rows[off]=clt(G,"x14","dsig")
    out["choppy H14 slope by grid offset"]=pd.DataFrame(rows).T.round(4)
    # by agitation and by window-half
    G=D[(D.pos%14==0)&(D.trend=="choppy")&(D.r28<0)].copy()
    G["half"]=np.where(G.w.str[1:].astype(int)<=9,"w1-9","w10-18")
    out["choppy down by agit"]=G.groupby("agit")["x14"].agg(["count","mean"]).round(4)
    out["choppy down by half"]=G.groupby("half")["x14"].agg(["count","mean"]).round(4)
    G["erq"]=pd.qcut(G.er,3,labels=False); G["rq"]=pd.qcut(G.r28,3,labels=False)
    out["choppy down er x r28 terciles"]=G.groupby(["rq","erq"])["x14"].agg(["count","mean"]).round(3)
    out["choppy down by coin"]=G.groupby("coin")["x14"].agg(["count","mean"]).round(3)
    return out
