def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            hi=b["high"].values; lo=b["low"].values; c=b["close"].values; n=len(b)
            fc=b["forecast"].values
            ph=np.full(n,False); pl=np.full(n,False)
            for i in range(2,n-2):
                if hi[i]>=hi[i-2:i+3].max(): ph[i]=True
                if lo[i]<=lo[i-2:i+3].min(): pl[i]=True
            HL=np.full(n,np.nan);HC=np.full(n,np.nan);LL=np.full(n,np.nan);LC=np.full(n,np.nan)
            for t in range(n):
                idx=np.arange(max(0,t-89),t-1)
                if len(idx)==0: continue
                hs=hi[idx][ph[idx]]; ab=hs[hs>=c[t]]
                if len(ab):
                    L=ab.min(); HL[t]=L; HC[t]=((hs>=L*0.98)&(hs<=L*1.02)).sum()
                ls=lo[idx][pl[idx]]; be=ls[ls<=c[t]]
                if len(be):
                    L2=be.max(); LL[t]=L2; LC[t]=((ls>=L2*0.98)&(ls<=L2*1.02)).sum()
            for t in range(1,n):
                rec=dict(coin=coin,w=w,pos=t,tr=b["regime_trend"].iloc[t],ag=b["regime_agitation"].iloc[t],
                         hbreak=(not np.isnan(HL[t-1])) and c[t]>HL[t-1] and c[t-1]>=HL[t-1]*0.95, hc=HC[t-1],
                         lbreak=(not np.isnan(LL[t-1])) and c[t]<LL[t-1] and c[t-1]<=LL[t-1]*1.05, lc=LC[t-1],
                         hnear=(not np.isnan(HL[t])) and c[t]>=HL[t]*0.98, hcn=HC[t],
                         lnear=(not np.isnan(LL[t])) and c[t]<=LL[t]*1.02, lcn=LC[t],
                         caseL=(fc[t]-np.min(fc[max(0,t-5):t+1]))>=2 and fc[t]>0)
                for h in [1,3,5,10]:
                    rec[f"r{h}"]=c[t+h]/c[t]-1 if t+h<n else np.nan
                # did it break the near level within 5 days?
                if rec["hnear"]:
                    rec["hbr5"]=float(np.nanmax(c[t+1:t+6])>HL[t]) if t+5<n else np.nan
                if rec["lnear"]:
                    rec["lbr5"]=float(np.nanmin(c[t+1:t+6])<LL[t]) if t+5<n else np.nan
                rows.append(rec)
    df=pd.DataFrame(rows)
    out={}
    def ev(mask,cnt,sign,h):
        g=df[df.pos%h==0]
        drift=g.groupby("coin")[f"r{h}"].mean()
        e=df[mask].dropna(subset=[f"r{h}"]).copy()
        # thin to one event per h-cell per coin-window
        e["cell"]=e.pos//h
        e=e.groupby(["coin","w","cell"]).head(1)
        e["ex"]=sign*(e[f"r{h}"]-e["coin"].map(drift))
        e["cb"]=e[cnt].clip(upper=5)
        r=e.groupby("cb")["ex"].agg(["count","mean","std"])
        r["t"]=r["mean"]/(r["std"]/np.sqrt(r["count"]))
        return r,e
    for h in [1,3,5,10]:
        out[f"highbreak_long_ex{h}_by_count"],e=ev(df.hbreak,"hc",1,h)
        out[f"lowbreak_short_ex{h}_by_count"],e2=ev(df.lbreak,"lc",-1,h)
    _,e=ev(df.lnear&(df.lcn>=3),"lcn",-1,3)
    out["lownear3_short_ex3_by_trend"]=e.groupby("tr")["ex"].agg(["count","mean"])
    out["lownear3_short_ex3_by_coin"]=e.groupby("coin")["ex"].agg(["count","mean"])
    _,e=ev(df.lnear,"lcn",-1,3)
    out["lownear_all_short_ex3_by_count"]=e.groupby("cb")["ex"].agg(["count","mean"])
    hn=df[df.hnear].dropna(subset=["hbr5"]); hn["cb"]=hn.hcn.clip(upper=5)
    out["high_visit_break5_share_by_count"]=hn.groupby("cb")["hbr5"].agg(["count","mean"])
    ln=df[df.lnear].dropna(subset=["lbr5"]); ln["cb"]=ln.lcn.clip(upper=5)
    out["low_visit_break5_share_by_count"]=ln.groupby("cb")["lbr5"].agg(["count","mean"])
    # record's own cases (forecast rise), explore half
    _,ec=ev(df.caseL,"hcn",1,5)
    out["record_cases_ex5"]=pd.Series(dict(n=len(ec),mean=ec.ex.mean(),t=ec.ex.mean()/(ec.ex.std()/np.sqrt(len(ec)))))
    out["record_cases_ex5_by_trend"]=ec.groupby("tr")["ex"].agg(["count","mean"])
    return out
