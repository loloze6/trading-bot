def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    bars=data["bars"]; days=data["days"]
    out={}
    # book daily returns, market-rise vs timing
    rows=[]
    for c in days:
        for w,d in days[c].items():
            b=bars[c][w].copy()
            b['day']=pd.to_datetime(b['timestamp']).dt.floor('D')
            pos=b.groupby('day')['postRebalance_current_allocation'].mean()
            dd=d.copy(); dd['day']=pd.to_datetime(dd['day']).dt.floor('D')
            dd['pos']=dd['day'].map(pos.shift(1))
            dd['coin']=c; dd['w']=w
            rows.append(dd)
    D=pd.concat(rows)
    D['year']=pd.to_datetime(D['day']).dt.year
    cm=D.groupby('coin')['coin_return'].mean()
    D['mkt']=D['pos']*D['coin'].map(cm)
    bk=D.groupby(['w','day'])[['book_return','coin_return','mkt']].mean().dropna()
    out['book']=pd.Series({'book_mean':bk.book_return.mean(),'hold_mean':bk.coin_return.mean(),'mkt_part':bk.mkt.mean(),
        'timing':bk.book_return.mean()-bk.mkt.mean(),'mean_pos':D.pos.mean(),
        'corr_book_hold':bk.book_return.corr(bk.coin_return),'n_days':len(bk)})
    D['timing']=D['book_return']-D['mkt']
    out['by_coin']=D.groupby('coin')[['book_return','coin_return','mkt','timing','pos']].mean()
    out['by_window']=D.groupby('w')[['book_return','coin_return','timing','pos']].mean()
    # cases: run-ending down bars, forward returns by run length, several horizons
    cs=[]
    for c in bars:
        for w,b in bars[c].items():
            cl=b['close'].values; n=len(cl)
            up=np.r_[False, cl[1:]>cl[:-1]]
            run=np.zeros(n,int)
            for i in range(1,n):
                run[i]=run[i-1]+1 if up[i] else 0
            vol=pd.Series(cl).pct_change().rolling(180).std().values
            ret60=pd.Series(cl).pct_change(360).values
            for i in range(1,n):
                if (not up[i]) and run[i-1]>=1 and cl[i]<cl[i-1]:
                    r={'coin':c,'w':w,'i':i,'run':run[i-1],
                       'gain':cl[i-1]/cl[i-run[i-1]-1]-1 if i-run[i-1]-1>=0 else np.nan,
                       'trend':ret60[i]}
                    for h in (1,3,6,18,42):
                        r[f'f{h}']=cl[i+h]/cl[i]-1 if i+h<n else np.nan
                    cs.append(r)
    C=pd.DataFrame(cs)
    # drift per coin per h from non-overlapping
    for h in (1,3,6,18,42):
        dr={}
        for c in bars:
            v=[]
            for w,b in bars[c].items():
                cl=b['close'].values; v+=list(cl[h::h]/cl[:-h:h][:len(cl[h::h])]-1)
            dr[c]=np.mean(v)
        C[f'u{h}']=C[f'f{h}']-C['coin'].map(dr)
    C['rb']=pd.cut(C.run,[0,1,2,3,5,8,40])
    g=C.groupby('rb')
    out['by_run']=pd.concat([g.size().rename('n')]+[g[f'u{h}'].mean() for h in (1,3,6,18,42)],axis=1)
    def tt(x): x=x.dropna(); return x.mean()/x.std()*np.sqrt(len(x))
    out['t_by_run_u18']=g['u18'].apply(tt)
    C['tb']=pd.cut(C.trend,[-9,-0.1,0.1,99],labels=['falling','choppy','rising'])
    out['run4plus_by_trend']=C[C.run>=4].groupby('tb')['u18'].agg(['size','mean',tt])
    out['corr_run_gain_u18']=pd.Series({'run':C[['run','u18']].corr().iloc[0,1],'gain':C[['gain','u18']].corr().iloc[0,1]})
    return out
