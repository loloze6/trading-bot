def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    frames=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True).copy()
            c=b['close']; rr=(b['high']-b['low'])/c
            r1=c.pct_change()
            sd=r1.rolling(60,min_periods=30).std()
            rng=(b['high']-b['low']).replace(0,np.nan)
            clv=(c-b['low'])/rng
            b['width']=rr/rr.rolling(60,min_periods=30).mean()
            b['dnz']=-r1/sd
            b['clv']=clv
            b['dn']=c<b['open']
            b['score']=np.where(b['dn']&(r1<0),b['width']*(1-clv),0.0)
            b['score2']=np.where(r1<0,b['dnz'],0.0)
            b['reg']=b['regime_trend'].astype(str)+'_'+b['regime_agitation'].astype(str)
            b['coin']=coin; b['w']=w; b['i']=np.arange(len(b))
            b['year']=pd.to_datetime(b['timestamp']).dt.year
            for H in (3,5,10,15,20):
                b[f'f{H}']=c.shift(-H)/c-1
            frames.append(b[['coin','w','i','year','reg','score','score2','width','clv','dn']+[f'f{H}' for H in (3,5,10,15,20)]])
    df=pd.DataFrame(pd.concat(frames,ignore_index=True))
    out={}
    for H in (3,5,10,15,20):
        g=df[df.i%H==0]
        m=g.groupby('coin')[f'f{H}'].mean()
        df[f'x{H}']=df[f'f{H}']-df.coin.map(m)
    res={}; byq={}
    for reg in ('rising_calm','rising_agitated'):
        for sc in ('score','score2'):
            for H in (3,5,10,15,20):
                d=df[(df.reg==reg)&(df[sc]>0)].dropna(subset=[f'x{H}']).copy()
                d['cell']=d.i//H
                # strongest event per grid cell
                e=d.loc[d.groupby(['coin','w','cell'])[sc].idxmax()]
                sl=stats.linregress(e[sc],e[f'x{H}'])
                res[(reg,sc,H)]={'n':len(e),'mean_x%':e[f'x{H}'].mean()*100,
                    't_mean':e[f'x{H}'].mean()/(e[f'x{H}'].std()/np.sqrt(len(e))),
                    'slope_t':sl.slope/sl.stderr}
                if reg=='rising_calm' and H in (5,10,15):
                    q=pd.qcut(e[sc],3,labels=False,duplicates='drop')
                    byq[f'{sc}_H{H}']=e.groupby(q)[f'x{H}'].mean()*100
                    if sc=='score' and H in (10,15):
                        hi=e[e[sc]>e[sc].median()]
                        out[f'rc_{sc}_H{H}_top_half_by_coin']=hi.groupby('coin')[f'x{H}'].agg(['mean','count'])
                        out[f'rc_{sc}_H{H}_top_half_by_year']=hi.groupby('year')[f'x{H}'].agg(['mean','count'])
    out['event_per_cell_summary']=pd.DataFrame(res).T
    out['rising_calm_tercile_excess_pct']=pd.DataFrame(byq)
    # baseline: rising calm grid excess, all bars
    base={}
    for H in (5,10,15):
        g=df[(df.reg=='rising_calm')&(df.i%H==0)].dropna(subset=[f'x{H}'])
        base[H]={'n':len(g),'mean_x%':g[f'x{H}'].mean()*100,'t':g[f'x{H}'].mean()/(g[f'x{H}'].std()/np.sqrt(len(g)))}
    out['rising_calm_all_grid_baseline']=pd.DataFrame(base).T
    return out
