"""The six names of v8 and v28 with too few case days on later.py's grid (a bet on one weekday or hour seldom falls on it): cases = the first bar with a forecast in each cell of the horizon, days pooled, all years.   VENV_PYTHON later/six.py"""
import sys; sys.argv=['x','x']; import later as LL, rule as Q, re, numpy as np, pandas as pd
from groups import S,REG,CO,js
for v in ('v8','v28'):
    for b in js(S/f'orchestration/combine/portfolios/{v}/portfolio.json')['books']:
        k=b['key']; 
        import hashlib
        if (LL.C/'common'/(hashlib.md5(k.encode()).hexdigest()+'.pkl')).exists():
            o=pd.read_pickle(LL.C/'common'/(hashlib.md5(k.encode()).hexdigest()+'.pkl'))
            if LL.ts(o['x']): continue
        run,i=k.split('__',1); pl=LL.plan_of(run,i,True).read_text(); crit=pl[pl.index('Criterion:'):]; h=re.search(r'Horizon: *(\d+)',crit); print(v,k[-85:],'horizon',h and h[1], '|', re.search(r'- Horizon: (.*)',crit)[1][:120])
        h=int(h[1]) if h else 24
        d=pd.read_csv(S/'04_backtest'/run/'common/backtests'/i/'chart_bars.csv.gz',usecols=['coin','window','timestamp','close','forecast']); d=d[d.coin.isin(CO)]; X=[]
        for (c,w),g in d.groupby(['coin','window'],sort=False):
            cl=g.close.to_numpy(float); f=g.forecast.fillna(0).to_numpy(float); n=len(g)-h; r=cl[h:]/cl[:-h]-1; j=np.arange(n); on=j[f[:n]!=0]; cell=on//h; first=on[np.r_[True,cell[1:]!=cell[:-1]]] if len(on) else on
            X.append(pd.DataFrame({'coin':c,'day':g.timestamp.str.slice(0,10).to_numpy()[first],'f':f[first],'r':r[first],'drift':0.})); X.append(pd.DataFrame({'coin':c,'day':None,'f':np.nan,'r':r[::h],'drift':1.}))
        x=pd.concat(X); dr=x[x.drift==1].groupby('coin').r.mean(); x=x[x.drift==0]; s=((x.r-x.coin.map(dr))*np.sign(x.f)).to_numpy(); w=np.abs(x.f.to_numpy()); print('   cases',len(x),'days',x.day.nunique(),'sized t pooled',round(Q.tday(s,x.day.to_numpy(),w)[1],2),'average',round(Q.tday(s,x.day.to_numpy())[1],2))
