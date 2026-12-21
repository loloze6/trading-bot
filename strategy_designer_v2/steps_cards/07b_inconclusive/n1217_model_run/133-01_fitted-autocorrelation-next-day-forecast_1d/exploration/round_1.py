import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    rows=[]
    RAW='debug_info.components.ac_times_move.last_history_value'
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b['close'].astype(float)
            d=pd.DataFrame({'coin':coin,'win':w,'pos':np.arange(len(b))})
            d['r0']=c/c.shift(1)-1
            for h in [1,2,3,5,10]:
                d[f'f{h}']=c.shift(-h)/c-1
            d['fc']=b['forecast'].astype(float)
            d['raw']=pd.to_numeric(b[RAW],errors='coerce')
            d['trend']=b['regime_trend']; d['agit']=b['regime_agitation']
            d['year']=pd.to_datetime(b['timestamp']).dt.year
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    # coin means per horizon on non-overlapping grid
    for h in [1,2,3,5,10]:
        m=D[D.pos%h==0].groupby('coin')[f'f{h}'].mean()
        D[f'x{h}']=D[f'f{h}']-D.coin.map(m)
    D['cont']=np.sign(D.raw)==np.sign(D.r0)  # AC>0
    def slope(g,y='x1',x='fc'):
        g=g[[x,y]].dropna(); g=g[g[x]!=0]
        if len(g)<10: return pd.Series({'n':len(g),'slope':np.nan,'t':np.nan})
        r=stats.linregress(g[x],g[y]); return pd.Series({'n':len(g),'slope':r.slope*1e4,'t':r.slope/r.stderr})
    out={}
    out['by coin']=D.groupby('coin').apply(slope)
    out['by window']=D.groupby('win').apply(slope)
    out['by AC sign (cont=AC>0)']=D.groupby('cont').apply(slope)
    out['by trend']=D.groupby('trend').apply(slope)
    out['by agitation']=D.groupby('agit').apply(slope)
    D['fq']=pd.qcut(D.fc.abs().replace(0,np.nan),4,labels=False)
    out['by |forecast| quartile']=D.groupby('fq').apply(slope)
    # signed-move mean: next return x sign(fc), by quartile
    D['sx1']=np.sign(D.fc)*D.x1
    out['mean signed x1 bps by quartile']=D.groupby('fq')['sx1'].agg(['count','mean']).assign(mean=lambda s:s['mean']*1e4)
    # horizons, non-overlapping
    hz={}
    for h in [1,2,3,5,10]:
        g=D[(D.pos%h==0)]
        s=slope(g,y=f'x{h}'); hz[h]=s
    out['horizon slopes (nonoverlap)']=pd.DataFrame(hz).T
    # fixed rules: momentum of last day (slope of x1 on r0 z)
    out['fixed rule: x1 on r0']=slope(D,y='x1',x='r0')
    out['fixed rule by coin']=D.groupby('coin').apply(lambda g:slope(g,'x1','r0'))
    out['fixed r0 by AC sign']=D.groupby('cont').apply(lambda g:slope(g,'x1','r0'))
    out['by year']=D.groupby('year').apply(slope)
    return out
