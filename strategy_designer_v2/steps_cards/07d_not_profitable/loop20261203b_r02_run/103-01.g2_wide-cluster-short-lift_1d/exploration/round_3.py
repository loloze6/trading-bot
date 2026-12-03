def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    H=[3,6,10]
    allf={h:{} for h in H}
    for coin,ws in data["bars"].items():
        for h in H:
            xs=[]
            for w,b in ws.items():
                c=b.close.reset_index(drop=True); xs+=list((c.shift(-h)/c-1).iloc[::h].dropna())
            allf[h][coin]=np.mean(xs)
    rows=[]; cases={h:[] for h in H}
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy().reset_index(drop=True)
            b["reg"]=((b.regime_trend=="choppy")&(b.regime_agitation=="calm")).values
            v=b.postRebalance_total_value
            b["bk_next"]=v.shift(-1)/v-1
            b["cn_next"]=b.close.shift(-1)/b.close-1
            b["pos"]=b.postRebalance_current_allocation
            b["r20"]=b.close/b.close.shift(20)-1
            b["r10"]=b.close/b.close.shift(10)-1
            b["day"]=pd.to_datetime(b.timestamp).dt.floor("D")
            b["coin"]=coin; b["w"]=w
            rows.append(b.loc[b.reg,["day","coin","w","bk_next","cn_next","pos","forecast","r20","r10"]])
            for h in H:
                f=b.close.shift(-h)/b.close-1
                g=b.iloc[::h].copy(); g["f"]=f.iloc[::h].values
                g=g[g.reg & g.f.notna()].copy()
                g["ex"]=g.f-allf[h][coin]
                cases[h].append(g[["coin","w","day","forecast","ex","r20","r10"]])
    R=pd.concat(rows,ignore_index=True).dropna(subset=["bk_next"])
    out={}
    def book(mask):
        x=R.copy(); x["b"]=np.where(mask.values,x.bk_next.values,0.0)
        D=x.groupby("day").b.mean().sort_index()
        eq=(1+D).cumprod(); dd=(eq/eq.cummax()-1).min()
        yr=eq.iloc[-1]**(365/len(D))-1
        return pd.Series({"yearly":yr,"maxdd":dd,"calmar":yr/abs(dd),"sharpe":D.mean()/D.std()*np.sqrt(365),"share_kept":float(mask[R.pos>0].mean())})
    out["book_variants"]=pd.DataFrame({
        "base":book(pd.Series(True,index=R.index)),
        "r20>0":book(R.r20>0),
        "r10>0":book(R.r10>0),
        "fc>10":book(R.forecast>10),
        "no_w18":book(R.w!="w18"),
    }).T
    for h in H:
        C=pd.concat(cases[h],ignore_index=True).dropna(subset=["r20"])
        C["fpos"]=C.forecast>0; C["r20pos"]=C.r20>0
        t=C.groupby(["r20pos","fpos"]).ex.agg(["size","mean","std"]); t["t"]=t["mean"]/(t["std"]/np.sqrt(t["size"]))
        out[f"h{h}_r20xfpos"]=t
        res={}
        for nm,s in [("all",C),("r20pos",C[C.r20>0]),("r20neg",C[C.r20<=0])]:
            sl=stats.linregress(s.forecast,s.ex); res[nm]=[len(s),sl.slope,sl.slope/sl.stderr]
        out[f"h{h}_slopes"]=pd.DataFrame(res,index=["n","slope","t"]).T
        C["fq"]=pd.cut(C.forecast,[-1,0.001,10,21])
        t=C.groupby("fq",observed=True).ex.agg(["size","mean","std"]); t["t"]=t["mean"]/(t["std"]/np.sqrt(t["size"]))
        out[f"h{h}_fq"]=t
    Rp=R[R.pos>0].copy(); Rp["r20pos"]=(Rp.r20>0).values
    out["inpos_r20sign"]=Rp.groupby("r20pos").agg(n=("bk_next","size"),bk=("bk_next","mean"),cn=("cn_next","mean"))
    out["inpos_w18_coin_r20"]=Rp[Rp.w=="w18"].groupby(["coin","r20pos"]).agg(n=("bk_next","size"),bk=("bk_next","sum"))
    return out
