def explore(data):
    import numpy as np, pandas as pd
    col='debug_info.components.deep_heavy_break.last_history_value'
    rows=[]
    drift={}
    for coin,ws in data['bars'].items():
        for H in (3,6):
            rr=[]
            for w,b in ws.items():
                c=b['close'].values
                idx=np.arange(0,len(c)-H,H)
                rr.append(c[idx+H]/c[idx]-1)
            rr=np.concatenate(rr); drift[(coin,H)]=rr.mean()
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b['close'].values; n=len(c)
            ph=b['high'].shift(1).rolling(6).max()
            rng=(b['high']-b['low']).shift(1).rolling(30).mean()
            vr=b['volume']/b['volume'].shift(1).rolling(30).mean()
            depth=(b['close']-ph)/rng
            ts=pd.to_datetime(b['timestamp'])
            seen=set()
            for t in range(n):
                if not (depth.iloc[t]>0): continue
                cell=t//3
                if cell in seen: continue
                seen.add(cell)
                r={'coin':coin,'w':w,'day':ts.iloc[t].normalize(),'year':ts.iloc[t].year,
                   'depth':depth.iloc[t],'vr':vr.iloc[t],'fc':b['forecast'].iloc[t],
                   'trend':b['regime_trend'].iloc[t]}
                for H in (3,6):
                    if t+H<n:
                        r['u%d'%H]=c[t+H]/c[t]-1-drift[(coin,H)]
                        r['tot%d'%H]=c[t+H]/c[t]-1
                rows.append(r)
    d=pd.DataFrame(rows).dropna(subset=['u3'])
    d['prod']=d['depth']*d['vr']
    def st(g,k='u3'):
        g=g.dropna(subset=[k])
        if len(g)<5: return pd.Series({'n':len(g)})
        dev=g.groupby('day')[k].sum(); D=len(dev)
        se=np.sqrt(D/(D-1)*(dev**2).sum())/len(g)
        return pd.Series({'n':len(g),'days':D,'mean%':g[k].mean()*100,'t':g[k].mean()/se})
    out={}
    d['dec']=pd.qcut(d['prod'],10,labels=False)
    out['prod_decile_u3']=d.groupby('dec').apply(st)
    out['prod_decile_prodmedian']=d.groupby('dec')['prod'].median()
    top=d[d['dec']>=8]
    out['top20_by_year']=top.groupby('year').apply(st)
    out['top20_by_coin']=top.groupby('coin').apply(st)
    out['top20_by_trend']=top.groupby('trend').apply(st)
    out['top20_tot3']=st(top,'tot3')
    out['top20_u6']=st(top,'u6')
    # forecast (standardised) deciles vs u3
    f=d[d['fc']>0].copy()
    f['fq']=pd.qcut(f['fc'].rank(method='first'),5,labels=False)
    out['fc_quint_u3']=f.groupby('fq').apply(st)
    out['corr_fc_prod_spearman']=float(f[['fc','prod']].corr(method='spearman').iloc[0,1])
    # log-product graded: regression slope of u3 on log(prod)
    lp=np.log(d['prod'].clip(lower=1e-6))
    out['spearman_prod_u3']=float(pd.Series(d['prod']).corr(d['u3'],method='spearman'))
    return out
