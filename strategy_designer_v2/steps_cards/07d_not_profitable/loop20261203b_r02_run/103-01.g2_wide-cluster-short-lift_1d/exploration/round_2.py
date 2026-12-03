def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    rows=[]; cases={3:[],6:[],10:[]}
    allf={h:{} for h in cases}
    for coin,ws in data["bars"].items():
        xs={h:[] for h in cases}
        for w,b in ws.items():
            b=b.copy().reset_index(drop=True)
            c=b.close
            for h in cases: xs[h]+=list((c.shift(-h)/c-1).iloc[::h].dropna())
        for h in cases: allf[h][coin]=np.mean(xs[h])
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.copy().reset_index(drop=True)
            b["reg"]=(b.regime_trend=="choppy")&(b.regime_agitation=="calm")
            v=b.postRebalance_total_value
            b["bk_next"]=v.shift(-1)/v-1
            b["cn_next"]=b.close.shift(-1)/b.close-1
            b["pos"]=b.postRebalance_current_allocation
            b["r3"]=b.close/b.close.shift(3)-1
            b["r20"]=b.close/b.close.shift(20)-1
            b["r10"]=b.close/b.close.shift(10)-1
            b["day"]=pd.to_datetime(b.timestamp).dt.floor("D")
            b["coin"]=coin; b["w"]=w
            rows.append(b[b.reg][["day","coin","w","bk_next","cn_next","pos","forecast","r3","r20","r10"]])
            for h in cases:
                b["f"]=b.close.shift(-h)/b.close-1
                g=b.iloc[::h]; g=g[g.reg & g.f.notna()].copy()
                g["ex"]=g.f-allf[h][coin]
                cases[h].append(g[["coin","w","forecast","ex","r3","r20","r10"]])
    R=pd.concat(rows).dropna(subset=["bk_next"])
    out={}
    def calmar(R,mask):
        x=R.copy(); x.loc[~mask,"bk_next"]=0.0
        D=x.groupby("day").bk_next.mean().sort_index()
        eq=(1+D).cumprod(); dd=(eq/eq.cummax()-1).min()
        yr=eq.iloc[-1]**(365/len(D))-1
        return pd.Series({"yearly":yr,"maxdd":dd,"calmar":yr/abs(dd),"sharpe":D.mean()/D.std()*np.sqrt(365)})
    out["book_variants"]=pd.DataFrame({
        "base":calmar(R,R.pos.notna()),
        "r20>0":calmar(R,R.r20>0),
        "r20>-5%":calmar(R,R.r20>-0.05),
        "r10>0":calmar(R,R.r10>0),
        "r3<0":calmar(R,R.r3<0),
    }).T
    for h in cases:
        C=pd.concat(cases[h]); C["fpos"]=C.forecast>0
        C["r20pos"]=C.r20>0
        t=C.groupby(["r20pos","fpos"]).ex.agg(["size","mean","std"]); t["t"]=t["mean"]/(t["std"]/np.sqrt(t["size"]))
        out[f"h{h}_r20sign"]=t
        t=C.groupby("fpos").ex.agg(["size","mean","std"]); t["t"]=t["mean"]/(t["std"]/np.sqrt(t["size"]))
        out[f"h{h}_all"]=t
        s=C[C.r20>0]
        if len(s)>5:
            sl=stats.linregress(s.forecast,s.ex); out[f"h{h}_slope_r20pos"]=pd.Series({"n":len(s),"slope":sl.slope,"t":sl.slope/sl.stderr})
        s=C[C.r20<=0]
        sl=stats.linregress(s.forecast,s.ex); out[f"h{h}_slope_r20neg"]=pd.Series({"n":len(s),"slope":sl.slope,"t":sl.slope/sl.stderr})
    Rp=R[R.pos>0]
    out["inpos_r20sign"]=Rp.groupby(Rp.r20>0).agg(n=("bk_next","size"),bk=("bk_next","mean"),cn=("cn_next","mean"))
    out["inpos_r20sign_w18"]=Rp[Rp.w=="w18"].groupby([Rp.coin,Rp.r20>0]).agg(n=("bk_next","size"),bk=("bk_next","sum"))
    return out
