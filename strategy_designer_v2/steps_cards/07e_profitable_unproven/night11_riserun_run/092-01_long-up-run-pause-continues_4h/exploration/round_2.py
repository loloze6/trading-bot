def explore(data):
    import numpy as np, pandas as pd
    bars=data["bars"]; days=data["days"]
    out={}
    H=18
    cs=[]
    drift={}; usual={}
    for c in bars:
        v=[]
        for w,b in bars[c].items():
            cl=b['close'].values
            idx=np.arange(0,len(cl)-H,H)
            v+=list(cl[idx+H]/cl[idx]-1)
        drift[c]=np.mean(v); usual[c]=np.std(v)
    for c in bars:
        for w,b in bars[c].items():
            cl=b['close'].values; n=len(cl)
            ts=pd.to_datetime(b['timestamp']).dt.floor('D').values
            up=np.r_[False, cl[1:]>cl[:-1]]
            run=np.zeros(n,int)
            for i in range(1,n):
                run[i]=run[i-1]+1 if up[i] else 0
            s=pd.Series(cl)
            r1d=s.pct_change(6)
            sw=r1d.rolling(180).std()  # 30-day swing on 4h returns proxy
            sw4=s.pct_change().rolling(180).std()
            agit=sw4.rolling(2190,min_periods=360).apply(lambda x:(x<=x[-1]).mean(),raw=True).values
            ret60=s.pct_change(360).values
            seen=set()
            for i in range(1,n-H):
                if (not up[i]) and run[i-1]>=1 and cl[i]<cl[i-1]:
                    cell=i//H
                    if cell in seen: continue
                    seen.add(cell)
                    f=cl[i+H]/cl[i]-1
                    cs.append({'coin':c,'w':w,'day':ts[i],'run':run[i-1],'trend':ret60[i],'agit':agit[i],
                               'u':f-drift[c],'tot':f,'str':(f-drift[c])/usual[c]})
    C=pd.DataFrame(cs)
    def ct(x):
        x=x.dropna(subset=['u'])
        if len(x)<5: return pd.Series({'n':len(x),'mean':np.nan,'t':np.nan,'days':0})
        dv=(x['u']-x['u'].mean()).groupby(x['day']).sum()
        D=len(dv); se=np.sqrt((dv**2).sum()*D/(D-1))/len(x)
        return pd.Series({'n':len(x),'mean':x['u'].mean(),'tot':x['tot'].mean(),'str':x['str'].mean(),'t':x['u'].mean()/se,'days':D})
    C['tb']=pd.cut(C.trend,[-9,-0.1,0.1,99],labels=['falling','choppy','rising'])
    C['ab']=np.where(C.agit>0.5,'agitated',np.where(C.agit.notna(),'calm','na'))
    C['rb']=pd.cut(C.run,[0,2,3,5,40],labels=['1-2','3','4-5','6+'])
    out['grid_all_by_run']=C.groupby('rb').apply(ct)
    out['grid_trend_by_run']=C.groupby(['tb','rb']).apply(ct)
    R=C[C.tb=='rising']
    out['rising_by_agit_run4plus']=R[R.run>=4].groupby('ab').apply(ct)
    out['rising_all_runs']=ct(R)
    out['rising_slope_run']=pd.Series({'corr_run_u':R[['run','u']].corr().iloc[0,1],
        'slope':np.polyfit(R.run.clip(upper=10),R.u,1)[0]})
    out['rising_run4plus_by_window']=R[R.run>=4].groupby('w')['u'].agg(['size','mean'])
    out['rising_run4plus_by_coin']=R[R.run>=4].groupby('coin').apply(ct)
    # book on days in rising trend vs not
    rows=[]
    for c in days:
        for w,d in days[c].items():
            b=bars[c][w]; s=b['close']
            tr=pd.Series(s.pct_change(360).values,index=pd.to_datetime(b['timestamp']).dt.floor('D')).groupby(level=0).last()
            dd=d.copy(); dd['day']=pd.to_datetime(dd['day']).dt.floor('D')
            dd['trend']=dd['day'].map(tr.shift(1)); rows.append(dd)
    Dd=pd.concat(rows)
    Dd['tb']=pd.cut(Dd.trend,[-9,-0.1,0.1,99],labels=['falling','choppy','rising'])
    out['book_by_trend']=Dd.groupby('tb')[['book_return','coin_return']].agg(['mean','size'])
    return out
