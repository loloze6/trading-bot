def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].values; h=b["high"].values; l=b["low"].values
            rng=(b["high"]-b["low"])
            mr=rng.rolling(30,min_periods=20).mean().shift(1)
            ret1=b["close"].pct_change()
            loc=(b["high"]-b["close"])/rng.replace(0,np.nan)
            n=len(b)
            for H in [1,2,3,5]:
                fwd=pd.Series(np.r_[c[H:]/c[:-H]-1,[np.nan]*H] if n>H else [np.nan]*n)
                b[f"f{H}"]=fwd.values
            b["rise"]=(b["close"]-b["close"].shift(1))/mr
            b["loc"]=loc; b["ret1"]=ret1
            b["cc"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            b["pos"]=np.arange(n); b["coin"]=coin; b["w"]=w
            b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            b["fc"]=b["forecast"]
            rows.append(b[["coin","w","year","pos","cc","rise","loc","ret1","f1","f2","f3","f5","fc","postRebalance_current_allocation"]])
    d=pd.concat(rows,ignore_index=True)
    out={}
    # drift per coin per H on grid
    drift={}
    for H in [1,2,3,5]:
        g=d[d.pos%H==0]
        drift[H]=g.groupby("coin")[f"f{H}"].mean()
    for H in [1,2,3,5]:
        d[f"u{H}"]=-(d[f"f{H}"]-d.coin.map(drift[H]))  # short side
    sig=d.cc&(d.ret1>0)&(d["loc"]<=0.25)
    out["counts"]=pd.Series({"bars":len(d),"cc":int(d.cc.sum()),"sig":int(sig.sum()),"fc_nonzero":int((d.fc<0).sum())})
    def summ(mask,H):
        x=d.loc[mask&(d.pos%H==0),f"u{H}"].dropna()
        return pd.Series({"n":len(x),"mean%":x.mean()*100,"t":x.mean()/(x.std()/np.sqrt(len(x))) if len(x)>2 else np.nan})
    out["sig_by_H"]=pd.DataFrame({H:summ(sig,H) for H in [1,2,3,5]}).T
    out["cc_all_by_H"]=pd.DataFrame({H:summ(d.cc,H) for H in [1,2,3,5]}).T
    out["cc_nonsig_by_H"]=pd.DataFrame({H:summ(d.cc&~sig,H) for H in [1,2,3,5]}).T
    # by rise tercile among signals, any-bar (not grid) for more cases, H=2
    s=d[sig].copy()
    s["rq"]=pd.qcut(s.rise,3,labels=["low","mid","high"])
    s["lq"]=pd.cut(s["loc"],[-0.01,0.05,0.12,0.25],labels=["top","near","quarter"])
    for H in [1,2,3]:
        out[f"by_rise_H{H}"]=s.groupby("rq")[f"u{H}"].agg(["count","mean","std"]).assign(t=lambda x:x["mean"]/(x["std"]/np.sqrt(x["count"])))
    out["by_loc_H2"]=s.groupby("lq")["u2"].agg(["count","mean","std"]).assign(t=lambda x:x["mean"]/(x["std"]/np.sqrt(x["count"])))
    out["by_coin_H2"]=s.groupby("coin")["u2"].agg(["count","mean","std"]).assign(t=lambda x:x["mean"]/(x["std"]/np.sqrt(x["count"])))
    out["by_year_H2"]=s.groupby("year")["u2"].agg(["count","mean"])
    # up days in cc by rise, any loc
    up=d[d.cc&(d.ret1>0)].copy()
    up["rq"]=pd.qcut(up.rise,4,labels=False)
    out["cc_up_by_rise_H2"]=up.groupby("rq")[["u1","u2","u3"]].mean()*100
    up["lq"]=pd.cut(up["loc"],[-0.01,0.25,0.5,0.75,1.01],labels=False)
    out["cc_up_by_loc_H2"]=up.groupby("lq")[["u1","u2","u3"]].agg(["mean","count"])
    out["corr_rise_u2_sig"]=float(s[["rise","u2"]].corr().iloc[0,1])
    out["fc_desc"]=d.loc[d.fc<0,"fc"].describe()
    return out
