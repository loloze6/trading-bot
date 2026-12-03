def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    def clt(df,col):
        s=df.groupby("day")[col].sum(); n=df.groupby("day")[col].count()
        m=df[col].mean(); dev=(df[col]-m); sd=dev.groupby(df["day"]).sum()
        se=np.sqrt((sd**2).sum())/len(df)
        return m/se if se>0 else np.nan, df["day"].nunique()
    out={}
    for H in [3,5,10]:
        rows=[]
        for coin,ws in data["bars"].items():
            gs=[]
            for w,b in ws.items():
                b=b.reset_index(drop=True)
                c=b["close"];hi=b["high"].rolling(20).max();lo=b["low"].rolling(20).min()
                tr=b["regime_trend"].where(b["regime_trend"]!="choppy")
                prev=tr.ffill()
                cc=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
                run=cc.groupby((~cc).cumsum()).cumsum()
                f=pd.DataFrame({"rp":(c-lo)/(hi-lo),"r20":c/c.shift(20)-1,
                    "fwd":c.shift(-H)/c-1,"cc":cc,"prev":prev.fillna("none"),"age":run,
                    "day":pd.to_datetime(b["timestamp"]).dt.floor("D"),"w":w,"coin":coin})
                gs.append(f.iloc[::H])
            G=pd.concat(gs);G["ex"]=G.fwd-G.fwd.mean();rows.append(G)
        D=pd.concat(rows);C=D[D.cc&D.ex.notna()].copy()
        t,nd=clt(C,"ex")
        out[f"H{H}_cc_mean_t_days"]=pd.Series({"n":len(C),"mean":C.ex.mean(),"t_day":t,"days":nd})
        x=C.dropna(subset=["rp"]).copy()
        x["rpc"]=x.rp-0.5
        X=np.c_[np.ones(len(x)),x.rpc];beta=np.linalg.lstsq(X,x.ex,rcond=None)[0]
        e=x.ex-X@beta;Xd=pd.DataFrame(X*e.values[:,None]).groupby(x.day.values).sum().values
        V=np.linalg.inv(X.T@X)@(Xd.T@Xd)@np.linalg.inv(X.T@X)
        out[f"H{H}_rp_slope"]=pd.Series({"n":len(x),"slope":beta[1],"t_day":beta[1]/np.sqrt(V[1,1])})
        if H==5:
            out["H5_by_prev_trend"]=C.groupby("prev").ex.agg(["count","mean"])
            C["ageb"]=pd.cut(C.age,[0,20,40,80,1000])
            out["H5_by_age"]=C.groupby("ageb").ex.agg(["count","mean"])
            x["half"]=np.where(x.rp<0.5,"low","high")
            out["H5_rp_half_by_window"]=x.groupby(["w","half"]).ex.mean().unstack()
            x["r20s"]=np.where(x.r20<0,"down","up")
            out["H5_r20sign"]=x.groupby("r20s").ex.agg(["count","mean"])
    # book: daily returns in cc, by prev day's coin return quartile
    rs=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            cc=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            pos=b["postRebalance_current_allocation"]
            nxt=b["close"].shift(-1)/b["close"]-1
            rs.append(pd.DataFrame({"cc":cc,"pos":pos,"g":pos*nxt,"r1":b["close"].pct_change(),"nxt":nxt}))
    R=pd.concat(rs);R=R[R.cc&R.nxt.notna()]
    out["cc_daily_nextret_by_r1_quart"]=R.groupby(pd.qcut(R.r1,4,labels=False)).nxt.agg(["count","mean"])
    out["cc_book_gain_in_pos"]=pd.Series({"share_in_pos":(R.pos!=0).mean(),"mean_gain":R.g.mean(),"mean_nxt_all":R.nxt.mean()})
    return out
