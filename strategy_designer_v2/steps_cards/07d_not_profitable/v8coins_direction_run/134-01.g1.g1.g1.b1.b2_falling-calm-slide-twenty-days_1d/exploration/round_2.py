def explore(data):
    import pandas as pd, numpy as np
    from scipy import stats
    bars=data["bars"]; out={}
    wkey=lambda w:int(w[1:])
    rows=[]
    for c in bars:
        for w,b in bars[c].items():
            b=b.copy().reset_index(drop=True)
            cl=b['close']; r=cl.pct_change(); vol=r.rolling(20).std()
            fz=(r/vol).shift(2)
            sl=(cl/cl.shift(2)-1)/vol
            sl2=(cl/cl.shift(2)-1)/vol.shift(2)
            inreg=(b.regime_trend=='falling')&(b.regime_agitation=='calm')
            df=pd.DataFrame({'coin':c,'w':wkey(w),'i':np.arange(len(b)),'fz':fz,'sl':sl,'inreg':inreg,
                             'r20p':cl/cl.shift(20)-1,'pos':b.postRebalance_current_allocation})
            for h in [3,5,10,15,20]:
                df['f%d'%h]=cl.shift(-h)/cl-1
            seg=[]
            for i in range(len(b)):
                p=cl.iloc[i:i+21]/cl.iloc[i]-1
                seg.append((p.max(), int(p.values.argmax()) if len(p) else np.nan))
            df['maxup20']=[s[0] for s in seg]
            rows.append(df)
    D=pd.concat(rows,ignore_index=True)
    R=D[D.inreg].dropna(subset=['f20','fz','sl'])
    base_mean=D.dropna(subset=['f20']).groupby(['coin','w']).apply(lambda g:g.iloc[::20]).f20.mean()
    out['drift20_all']=base_mean
    sig=R[(R.fz<=-2)&(R.sl<0)]
    reb=R[(R.fz<=-2)&(R.sl>=0)]
    slideonly=R[(R.fz>-1)&(R.sl<=-0.5)]
    def summ(x):
        s={}
        for h in [3,5,10,15,20]:
            v=x['f%d'%h]; s['f%d'%h]=v.mean(); s['t%d'%h]=v.mean()/(v.std()/np.sqrt(len(v))) if len(v)>2 else np.nan
        s['n']=len(x); s['sd10']=x.f10.std(); s['sd20']=x.f20.std(); s['maxup']=x.maxup20.mean()
        return pd.Series(s)
    out['sig_vs_rebound_vs_slideonly']=pd.DataFrame({'signal':summ(sig),'rebounded':summ(reb),'slide_no_fall':summ(slideonly),'all_regime':summ(R)}).T
    # signal by fall size and r20p
    out['sig_by_fz']=sig.groupby(pd.qcut(sig.fz,3,labels=False,duplicates='drop')).apply(lambda g:pd.Series({'n':len(g),'lo':g.fz.min(),'hi':g.fz.max(),'f10':g.f10.mean(),'f20':g.f20.mean(),'maxup':g.maxup20.mean()}))
    out['sig_by_r20p']=sig.groupby(pd.qcut(sig.r20p,3,labels=False,duplicates='drop')).apply(lambda g:pd.Series({'n':len(g),'lo':g.r20p.min(),'hi':g.r20p.max(),'f10':g.f10.mean(),'f20':g.f20.mean(),'maxup':g.maxup20.mean()}))
    out['sig_by_sl']=sig.groupby(pd.qcut(sig.sl,3,labels=False,duplicates='drop')).apply(lambda g:pd.Series({'n':len(g),'lo':g.sl.min(),'hi':g.sl.max(),'f10':g.f10.mean(),'f20':g.f20.mean()}))
    # baseline for r20p condition without signal (non-overlapping grid of regime days)
    G=R.groupby(['coin','w']).apply(lambda g:g.iloc[::20]).reset_index(drop=True)
    out['regime_grid_by_r20p_thirds_cut_as_sig']=G.groupby(pd.cut(G.r20p,[-9,sig.r20p.quantile(1/3),sig.r20p.quantile(2/3),9])).f20.agg(['size','mean'])
    out['sig_by_window']=sig.groupby('w').agg(n=('f20','size'),f10=('f10','mean'),f20=('f20','mean'))
    # second half of hold: f20 - f10 path
    sig2=sig.assign(late=(1+sig.f20)/(1+sig.f10)-1)
    out['late_half']=pd.Series({'mean_late':sig2.late.mean(),'sd_late':sig2.late.std(),'t_late':sig2.late.mean()/(sig2.late.std()/np.sqrt(len(sig2))),'mean_early':sig2.f10.mean(),'sd_early':sig2.f10.std()})
    return out
