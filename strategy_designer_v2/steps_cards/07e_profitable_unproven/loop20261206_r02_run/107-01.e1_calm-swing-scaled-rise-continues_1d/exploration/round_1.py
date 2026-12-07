import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            v=b["postRebalance_total_value"].astype(float); c=b["close"].astype(float)
            b["bk"]=v.shift(-1)/v-1; b["cr"]=c.shift(-1)/c-1
            b["pos"]=b["postRebalance_current_allocation"].astype(float)
            b["raw"]=b.get("debug_info.components.swing_rise.last_history_value")
            for h in [1,5,10,20]:
                b[f"f{h}"]=c.shift(-h)/c-1
            b["i"]=np.arange(len(b))
            b["coin"]=coin; b["w"]=w
            b["year"]=pd.to_datetime(b["timestamp"]).dt.year
            b["day"]=pd.to_datetime(b["timestamp"]).dt.floor("D")
            rows.append(b)
    d=pd.concat(rows,ignore_index=True)
    drift=d.groupby("coin")["cr"].mean()
    d["drift"]=d["coin"].map(drift)
    for h in [5,10,20]:
        g=d[d["i"]%h==0].groupby("coin")[f"f{h}"].mean()
        d[f"x{h}"]=d[f"f{h}"]-d["coin"].map(g)
    rc=d[(d.regime_trend=="rising")&(d.regime_agitation=="calm")&d.bk.notna()].copy()
    rc["mkt"]=rc.pos*rc.drift; rc["tim"]=rc.pos*(rc.cr-rc.drift)
    daily=rc.groupby("day")[["bk","cr","mkt","tim","pos"]].mean()
    out={}
    out["book_decomp_bps"]=(daily.mean()*1e4).round(2)
    out["n_days"]=len(daily)
    def tt(s): s=s.dropna(); return pd.Series({"mean_bps":s.mean()*1e4,"t":s.mean()/s.std()*np.sqrt(len(s)),"n":len(s)})
    out["by_coin"]=rc.groupby("coin").apply(lambda x: pd.Series({"coindays":len(x),"bk_bps":x.bk.mean()*1e4,"cr_bps":x.cr.mean()*1e4,"mkt_bps":x.mkt.mean()*1e4,"tim_bps":x.tim.mean()*1e4,"sum_bk":x.bk.sum()})).round(2)
    out["by_year"]=rc.groupby("year").apply(lambda x: pd.Series({"coindays":len(x),"bk_bps":x.bk.mean()*1e4,"cr_bps":x.cr.mean()*1e4,"tim_bps":x.tim.mean()*1e4,"pos":x.pos.mean()})).round(2)
    # forecast terciles: forward excess returns on grids
    res=[]
    for h in [1,5,10,20]:
        s=rc[rc["i"]%h==0].copy() if h>1 else rc.copy()
        col=f"x{h}" if h>1 else None
        if h==1: s["y"]=s.cr-s.drift
        else: s["y"]=s[col]
        s=s[s.raw.notna()&s.y.notna()]
        r=stats.spearmanr(s.raw,s.y)
        q=pd.qcut(s.raw.rank(method="first"),3,labels=["lo","mid","hi"])
        m=s.groupby(q)["y"].mean()*100
        res.append(pd.Series({"h":h,"n":len(s),"rho":r[0],"p":r[1],"lo%":m["lo"],"mid%":m["mid"],"hi%":m["hi"],"neg_raw_mean%":s[s.raw<=0].y.mean()*100,"pos_raw_mean%":s[s.raw>0].y.mean()*100,"n_neg":(s.raw<=0).sum()}))
    out["fcst_vs_fwd_excess"]=pd.DataFrame(res).round(4)
    # in position vs flat in regime
    rc["inpos"]=rc.pos>0.01
    out["inpos_vs_flat"]=rc.groupby("inpos").apply(lambda x: pd.Series({"n":len(x),"cr_bps":x.cr.mean()*1e4,"excess_bps":(x.cr-x.drift).mean()*1e4,"t":tt(x.cr-x.drift)["t"]})).round(3)
    # concentration of book gain in top days
    s=daily.bk.sort_values(ascending=False)
    out["top_days_share"]=pd.Series({"top10_sum/total":s.head(10).sum()/s.sum(),"top5%_sum/total":s.head(int(len(s)*.05)).sum()/s.sum(),"total":s.sum()}).round(3)
    # regime age: days since entering rising calm
    return out
