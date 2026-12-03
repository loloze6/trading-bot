def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b["close"].values; n=len(b)
            rng=(b["high"]-b["low"])
            mr=rng.rolling(30,min_periods=20).mean().shift(1)
            for H in [1,2,3,5]:
                b[f"f{H}"]=np.r_[c[H:]/c[:-H]-1,[np.nan]*H] if n>H else np.nan
            b["rise"]=(b["close"]-b["close"].shift(1))/mr
            b["loc"]=(b["high"]-b["close"])/rng.replace(0,np.nan)
            b["ret1"]=b["close"].pct_change()
            b["body"]=(b["close"]-b["open"])/rng.replace(0,np.nan)
            b["cc"]=(b["regime_trend"]=="choppy")&(b["regime_agitation"]=="calm")
            b["pos"]=np.arange(n); b["coin"]=coin; b["w"]=w
            b["fc"]=b["forecast"]
            b["fcprev"]=b["forecast"].shift(1).fillna(0)
            b["alloc"]=b["postRebalance_current_allocation"]
            b["gain"]=b["alloc"]*(b["close"].shift(-1)/b["close"]-1)
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    allb=d
    drift={H:allb[allb.pos%H==0].groupby("coin")[f"f{H}"].mean() for H in [1,2,3,5]}
    for H in [1,2,3,5]:
        d[f"u{H}"]=-(d[f"f{H}"]-d.coin.map(drift[H]))
    out={}
    out["drift2_by_coin_%"]=drift[2]*100
    # step-5 style cases: forecast rising >=2 on short side, first per 2-bar grid cell
    d["cell"]=d.pos//2
    cs=d[(d.fc<0)&((d.fcprev-d.fc)>=2)]
    cs=cs.groupby(["coin","w","cell"]).head(1)
    out["step5style_cases"]=pd.Series({"n":len(cs),"mean_u2%":cs.u2.mean()*100,"t":cs.u2.mean()/(cs.u2.std()/np.sqrt(len(cs))),"share_fc_-20":(cs.fc<=-19.99).mean()})
    out["cases_by_window"]=cs.groupby("w")["u2"].agg(["count","mean"]).assign(mean=lambda x:x["mean"]*100)
    out["cases_by_fc_bin"]=cs.assign(fb=pd.cut(cs.fc,[-20.01,-19.99,-10,0])).groupby("fb")["u2"].agg(["count","mean"])
    # in cc, signal days: by body share (open->close as share of range) and rise
    sig=d[d.cc&(d.ret1>0)&(d["loc"]<=0.25)].copy()
    sig["bq"]=pd.qcut(sig.body,3,labels=["smallbody","mid","bigbody"])
    out["sig_by_body_u2"]=sig.groupby("bq")[["u1","u2","u3"]].agg(["mean","count"])
    sig["rq"]=pd.qcut(sig.ret1,3,labels=["small","mid","big"])
    out["sig_by_ret1_u2"]=sig.groupby("rq")[["u1","u2","u3"]].mean()*100
    # cc up days with rise grading split by loc high vs not
    up=d[d.cc&(d.ret1>0)].copy()
    up["hi"]=up["loc"]<=0.25
    up["rq"]=pd.qcut(up.rise,3,labels=["low","mid","high"])
    out["up_rise_x_hi_u2"]=up.pivot_table(index="rq",columns="hi",values="u2",aggfunc="mean")*100
    # cc down days for comparison
    dn=d[d.cc&(d.ret1<=0)]
    out["cc_down_u2"]=pd.Series({"n":len(dn),"mean%":dn.u2.mean()*100})
    # book gain by window
    out["gain_by_window_bps"]=d.groupby("w")["gain"].agg(lambda x:x.sum()*1e4)
    return out
