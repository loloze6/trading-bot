def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    H=20
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b["close"].astype(float)
            r1=c.pct_change()
            sd=r1.rolling(20).std()
            df=pd.DataFrame({"coin":coin,"w":w,"pos":np.arange(len(b))})
            df["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            df["z1"]=r1/sd
            df["z1lag2"]=df["z1"].shift(2)
            df["z2"]=(c/c.shift(2)-1)/sd
            df["z3"]=(c/c.shift(3)-1)/sd
            df["fwd"]=c.shift(-H)/c-1
            df["fwd10"]=c.shift(-10)/c-1
            df["trend"]=b["regime_trend"].astype(str)
            df["agit"]=b["regime_agitation"].astype(str)
            df["reg"]=df["trend"]+" "+df["agit"]
            df["cell"]=df["pos"]//H
            rows.append(df)
    a=pd.concat(rows,ignore_index=True)
    g=a[a["pos"]%H==0].dropna(subset=["fwd"])
    drift=g.groupby("coin")["fwd"].mean(); usual=g.groupby("coin")["fwd"].std()
    a["un"]=a["fwd"]-a["coin"].map(drift)
    a["str"]=a["un"]/a["coin"].map(usual)
    def ct(d,col="un"):
        d=d.dropna(subset=[col])
        if len(d)<3: return pd.Series({"n":len(d),"days":d["day"].nunique(),"mean":d[col].mean(),"t":np.nan})
        m=d[col].mean(); s=(d[col]-m).groupby(d["day"]).sum(); G=len(s)
        se=np.sqrt((s**2).sum()*G/(G-1))/len(d)
        return pd.Series({"n":len(d),"days":G,"mean":m,"t":m/se})
    out={}
    # sharp fall on day t (z1<=-2): fall day itself, by agitation, graded by fall size
    fd=a[a["z1"]<=-2].dropna(subset=["un"]).sort_values("pos").groupby(["coin","w","cell"]).head(1).copy()
    out["fallday_by_agit"]=fd.groupby("agit").apply(ct).round(4)
    fd["fq"]=pd.cut(fd["z1"],[-99,-3,-2.5,-2])
    out["fallday_by_agit_size"]=fd.groupby(["agit","fq"]).apply(ct).round(4)
    # two days after the fall, calm, any trend, graded by z2
    ev=a[(a["z1lag2"]<=-2)].dropna(subset=["un"]).sort_values("pos").groupby(["coin","w","cell"]).head(1).copy()
    ev["recov"]=pd.cut(ev["z2"],[-99,-1,0,1,99])
    out["after2_by_agit_recov"]=ev.groupby(["agit","recov"]).apply(ct).round(4)
    sp={}
    for k,d in ev.groupby("agit"):
        if len(d)>10:
            s=stats.spearmanr(d["z2"],d["un"]); sp[k]=(len(d),round(s[0],3),round(s[1],4))
    out["spearman_z2_un_after_fall"]=pd.DataFrame(sp,index=["n","rho","p"]).T
    # two-day slide without sharp fall (control) in calm
    ctl=a[(a["z1lag2"]>-1)&(a["z2"]<=-1)].dropna(subset=["un"]).sort_values("pos").groupby(["coin","w","cell"]).head(1)
    out["slide_no_fall_by_agit"]=ctl.groupby("agit").apply(ct).round(4)
    # leave-one-coin-out, calm sharp fall (2 days after)
    cal=ev[ev["agit"]=="calm"]
    out["calm_after2_by_coin"]=cal.groupby("coin").apply(ct).round(4)
    out["calm_after2_by_trend"]=cal.groupby("trend").apply(ct).round(4)
    # 10-day horizon
    a["un10"]=a["fwd10"]-a["coin"].map(a[a["pos"]%10==0].groupby("coin")["fwd10"].mean())
    ev10=a[(a["z1lag2"]<=-2)].dropna(subset=["un10"]).sort_values("pos").groupby(["coin","w",a["pos"]//10]).head(1)
    out["calm_after2_10d_by_agit"]=ev10.groupby("agit").apply(lambda d: ct(d,"un10")).round(4)
    # grid choppy calm by window half
    gg=a[(a["pos"]%H==0)].dropna(subset=["un"])
    gg["wn"]=gg["w"].str[1:].astype(int)
    gg["half"]=np.where(gg["wn"]<=9,"w1-9","w10-18")
    out["grid_calm_by_half_trend"]=gg[gg["agit"]=="calm"].groupby(["half","trend"]).apply(ct).round(4)
    return out
