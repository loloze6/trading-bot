def explore(data):
    import numpy as np, pandas as pd
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.sort_values("timestamp").reset_index(drop=True)
            ts=pd.to_datetime(b["timestamp"],utc=True)
            c=b["close"].astype(float).values
            n=len(c)
            r4=pd.Series(c).pct_change(4)
            mabs=r4.abs().rolling(720,min_periods=200).mean()
            z=(r4/mabs).values
            hr=ts.dt.hour.values
            fc=b["forecast"].astype(float).values
            for i in range(4,n-8):
                if (hr[i]+1)%24!=0 or np.isnan(z[i]): continue
                rows.append({"coin":coin,"w":w,"z":z[i],"fc":fc[i],
                    "agit":b["regime_agitation"].iat[i],"trend":b["regime_trend"].iat[i],
                    "day":(ts.iat[i]+pd.Timedelta(hours=1)).floor("D"),
                    "year":ts.iat[i].year,"f8":c[i+8]/c[i]-1})
    d=pd.DataFrame(rows)
    d["x8"]=d["f8"]-d.groupby("coin")["f8"].transform("mean")
    d["s8"]=-np.sign(d["z"])*d["x8"]
    d["side"]=np.where(d.z>0,"after_rise","after_fall")
    def dayt(g,col="s8",wcol=None):
        g=g.dropna(subset=[col])
        if len(g)<20: return pd.Series({"n":len(g)})
        w=g[wcol].abs() if wcol else pd.Series(1.0,index=g.index)
        dev=(g[col]*w)
        m=dev.sum()/w.sum()
        ds=((g[col]-m)*w).groupby(g["day"]).sum()
        se=np.sqrt((ds**2).sum())/w.sum()
        return pd.Series({"n":len(g),"days":g["day"].nunique(),"mean_bp":m*1e4,"t_day":m/se})
    calm=d[d.agit=="calm"].copy()
    act=calm[calm.fc!=0].copy()
    out={}
    out["calm_all_eq"]=dayt(calm)
    out["calm_all_wz"]=dayt(calm,wcol="z")
    out["active_fc_weighted"]=dayt(act.assign(s8f=np.sign(act.fc)*act.x8),"s8f","fc")
    out["active_sign_agree"]=float((np.sign(act.fc)==-np.sign(act.z)).mean())
    out["calm_side"]=calm.groupby("side").apply(dayt)
    out["calm_side_wz"]=calm.groupby("side").apply(lambda g:dayt(g,wcol="z"))
    r=calm[calm.side=="after_rise"].copy()
    r["t3"]=pd.qcut(r.z,3,labels=["low","mid","high"])
    out["rise_by_size_third"]=r.groupby("t3").apply(dayt)
    out["rise_by_coin"]=r.groupby("coin").apply(dayt)
    out["rise_by_year"]=r.groupby("year").apply(dayt)
    out["rise_by_trend"]=r.groupby("trend").apply(dayt)
    f=calm[calm.side=="after_fall"].copy()
    out["fall_by_year"]=f.groupby("year").apply(dayt)
    out["agitated_side"]=d[d.agit=="agitated"].groupby("side").apply(dayt)
    return out
