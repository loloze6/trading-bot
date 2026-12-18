def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars=data["bars"]; days=data["days"]; trades=data["trades"]
    out={}
    wkey=lambda w:int(w[1:])
    # regime-day book
    rows=[]
    for c in days:
        for w,d in days[c].items():
            b=bars[c][w].copy()
            b['day']=pd.to_datetime(b['timestamp']).dt.floor('D')
            bl=b.groupby('day').last()
            dd=d.copy(); dd['day']=pd.to_datetime(dd['day']).dt.floor('D')
            dd=dd.set_index('day')
            dd['inreg']=(bl['regime_trend']=='falling')&(bl['regime_agitation']=='calm')
            dd['pos']=bl['postRebalance_current_allocation']
            dd['nb']=dd['book_return'].shift(-1); dd['nc']=dd['coin_return'].shift(-1)
            dd['ret20p']=dd['close']/dd['close'].shift(20)-1
            dd['ret5p']=dd['close']/dd['close'].shift(5)-1
            dd['coin']=c; dd['w']=wkey(w)
            rows.append(dd.reset_index())
    D=pd.concat(rows); R=D[D.inreg & D.nb.notna()]
    bk=R.groupby(['w','day']).agg(b=('nb','mean'),h=('nc','mean'),pos=('pos','mean'),n=('coin','count')).reset_index().sort_values(['w','day'])
    v=(1+bk.b).cumprod(); dd_=v/v.cummax()-1
    bk['dd']=dd_.values; bk['v']=v.values
    out['book']=pd.Series({'days':len(bk),'mean_bps':bk.b.mean()*1e4,'sd':bk.b.std(),'maxdd':dd_.min(),'final':v.iloc[-1]})
    # drawdown episodes
    eps=[];peak=0;i0=0
    arr=bk.reset_index(drop=True)
    vv=arr.v.values; pk=np.maximum.accumulate(vv)
    inn=False
    for i in range(len(vv)):
        if vv[i]<pk[i] and not inn: inn=True; s=i
        if inn and (vv[i]>=pk[i] or i==len(vv)-1):
            seg=arr.iloc[s:i+1]; t=seg.v.idxmin()
            eps.append({'start_w':arr.w[s],'depth':(arr.v[t]/pk[t]-1),'days_to_trough':t-s+1,'len':i-s+1,
                        'mean_pos_to_trough':arr.pos[s:t+1].mean(),'hold_ret_to_trough':(1+arr.h[s:t+1]).prod()-1})
            inn=False
    E=pd.DataFrame(eps).sort_values('depth').head(6); out['falls']=E
    out['book_by_window']=bk.groupby('w').agg(days=('b','size'),sum_b=('b','sum'),held=('pos',lambda x:(x!=0).mean()))
    # trades
    tl=[]
    for c in trades:
        for w,t in trades[c].items():
            if t is None or len(t)==0: continue
            b=bars[c][w].copy(); b['ts']=pd.to_datetime(b['timestamp'])
            b=b.set_index('ts'); cl=b['close']; r=cl.pct_change(); vol=r.rolling(20).std()
            for _,x in t.iterrows():
                et=pd.to_datetime(x.entry_time); xt=pd.to_datetime(x.exit_time)
                if et not in cl.index: continue
                i=cl.index.get_loc(et)
                f={'coin':c,'w':wkey(w),'pnl':x.net_profit_loss_percent,'side':x.side}
                f['ret20p']=cl.iloc[i]/cl.iloc[i-20]-1 if i>=20 else np.nan
                f['ret5p']=cl.iloc[i]/cl.iloc[i-5]-1 if i>=5 else np.nan
                f['slide']=(cl.iloc[i]/cl.iloc[i-2]-1)/vol.iloc[i] if i>=21 else np.nan
                f['fallz']=r.iloc[i-2]/vol.iloc[i-2] if i>=22 else np.nan
                f['volratio']=vol.iloc[i]/r.iloc[max(0,i-60):i].std() if i>=30 else np.nan
                seg=cl.iloc[i:i+21]
                path=seg/cl.iloc[i]-1
                f['fwd5']=path.iloc[min(5,len(path)-1)]; f['fwd10']=path.iloc[min(10,len(path)-1)]; f['fwd20']=path.iloc[-1]
                f['maxup']=path.max()
                f['above_fallclose_by5']=(seg.iloc[:6]>cl.iloc[i-2]).any()
                tl.append(f)
    T=pd.DataFrame(tl)
    out['trades_n']=pd.Series({'n':len(T),'mean_pnl':T.pnl.mean(),'win':(T.pnl>0).mean(),'worst':T.pnl.min(),'shortshare':(T.side=='SHORT').mean()})
    out['fwd_means']=T[['fwd5','fwd10','fwd20','maxup']].describe().T
    for col in ['ret20p','ret5p','slide','fallz','volratio']:
        q=T[col].dropna()
        if len(q)<8: continue
        g=pd.qcut(T[col],3,labels=False,duplicates='drop')
        out['by_'+col]=T.groupby(g).agg(n=('pnl','size'),lo=(col,'min'),hi=(col,'max'),pnl=('pnl','mean'),fwd20=('fwd20','mean'),maxup=('maxup','mean'))
    out['by_rebound_above_fallclose_5d']=T.groupby('above_fallclose_by5').agg(n=('pnl','size'),pnl=('pnl','mean'),fwd20=('fwd20','mean'))
    out['by_coin']=T.groupby('coin').agg(n=('pnl','size'),pnl=('pnl','mean'))
    # conditional rest after rebound: from day5 to day20
    T['rest']=(1+T.fwd20)/(1+T.fwd5)-1
    out['rest_after5_by_fwd5sign']=T.groupby(T.fwd5>0).agg(n=('rest','size'),rest=('rest','mean'))
    # all falling calm days baseline vs ret20p
    D['f20']=D.groupby(['coin','w'])['close'].transform(lambda s:s.shift(-20)/s-1)
    G=D[D.inreg].dropna(subset=['f20','ret20p'])
    G=G.groupby(['coin','w']).apply(lambda g:g.iloc[::20]).reset_index(drop=True)
    out['regime_grid_by_ret20p']=G.groupby(pd.qcut(G.ret20p,3,labels=False)).agg(n=('f20','size'),lo=('ret20p','min'),hi=('ret20p','max'),f20=('f20','mean'))
    return out
