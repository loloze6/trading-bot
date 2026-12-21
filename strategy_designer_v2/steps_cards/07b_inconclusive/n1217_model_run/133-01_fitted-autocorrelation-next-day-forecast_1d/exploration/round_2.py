import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    RAW='debug_info.components.ac_times_move.last_history_value'
    rows=[]
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b['close'].astype(float)
            d=pd.DataFrame({'coin':coin,'win':w,'pos':np.arange(len(b))})
            d['r0']=c/c.shift(1)-1
            for h in [1,2,3,5]:
                d[f'f{h}']=c.shift(-h)/c-1
            d['raw']=pd.to_numeric(b[RAW],errors='coerce')
            d['ac']=d['r0'].rolling(60,min_periods=40).corr(d['r0'].shift(1))
            sd=d['r0'].rolling(60,min_periods=40).std()
            d['z']=d['r0']/sd
            d['day']=pd.to_datetime(b['timestamp']).dt.floor('D')
            d['year']=pd.to_datetime(b['timestamp']).dt.year
            d['trend']=b['regime_trend']; d['agit']=b['regime_agitation']
            rows.append(d)
    D=pd.concat(rows,ignore_index=True)
    for h in [1,2,3,5]:
        m=D[D.pos%h==0].groupby('coin')[f'f{h}'].mean()
        D[f'x{h}']=D[f'f{h}']-D.coin.map(m)
    D['acpos']=np.sign(D.raw)==np.sign(D.r0)
    D['acpos']=D['acpos'].where(D.raw.notna()&(D.raw!=0))
    D['rev1']=-np.sign(D.r0)*D.x1   # reversal-signed unusual move
    D['revtot1']=-np.sign(D.r0)*D.f1
    def daily_t(g,col):
        g=g.dropna(subset=[col])
        s=g.groupby('day')[col].sum(); cnt=g.groupby('day')[col].count()
        mean=g[col].mean()
        dev=(g[col]-mean).groupby(g['day']).sum()
        se=np.sqrt((dev**2).sum())/len(g)
        return pd.Series({'n':len(g),'days':s.size,'mean_bps':mean*1e4,'t_day':mean/se if se>0 else np.nan})
    out={}
    P=D[D.acpos==True]; N=D[D.acpos==False]
    out['reversal move, AC>0']=daily_t(P,'rev1')
    out['reversal total move, AC>0']=daily_t(P,'revtot1')
    out['reversal move, AC<0']=daily_t(N,'rev1')
    out['Welch AC>0 minus AC<0 of continuation x1']=pd.Series(dict(zip(['t','p'],stats.ttest_ind(-P.rev1.dropna(),-N.rev1.dropna(),equal_var=False))))
    out['AC>0 reversal by coin']=P.groupby('coin').apply(lambda g:daily_t(g,'rev1'))
    out['AC>0 reversal by year']=P.groupby('year').apply(lambda g:daily_t(g,'rev1'))
    P=P.copy()
    P['zq']=pd.qcut(P.z.abs(),4,labels=False)
    out['AC>0 reversal by |z last move| quartile']=P.groupby('zq').apply(lambda g:daily_t(g,'rev1'))
    P['aq']=pd.qcut(P.ac,3,labels=False,duplicates='drop')
    out['AC>0 reversal by AC tercile']=P.groupby('aq').apply(lambda g:daily_t(g,'rev1'))
    out['AC>0 reversal by trend']=P.groupby('trend').apply(lambda g:daily_t(g,'rev1'))
    out['AC>0 reversal by agitation']=P.groupby('agit').apply(lambda g:daily_t(g,'rev1'))
    hz={}
    for h in [1,2,3,5]:
        g=P[P.pos%h==0].copy(); g['v']=-np.sign(g.r0)*g[f'x{h}']
        hz[h]=daily_t(g,'v')
    out['AC>0 reversal by horizon (nonoverlap)']=pd.DataFrame(hz).T
    # all bars: graded reversal slope on z within AC>0 vs AC<0
    def sl(g):
        g=g[['z','x1']].dropna(); r=stats.linregress(g.z,g.x1); return pd.Series({'n':len(g),'slope_bps':r.slope*1e4,'t':r.slope/r.stderr})
    out['x1 on z by AC sign']=D.dropna(subset=['acpos']).groupby('acpos').apply(sl)
    D['acq']=pd.qcut(D.ac,5,labels=False)
    out['x1 on z by recomputed AC quintile']=D.groupby('acq').apply(sl)
    out['share AC>0 bars']=float((D.acpos==True).mean())
    return out
