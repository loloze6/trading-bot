def explore(data):
    import numpy as np, pandas as pd
    col='debug_info.components.deep_heavy_break.last_history_value'
    rows=[]
    drift={}
    for coin,ws in data['bars'].items():
        for H in (1,3,6,12):
            rr=[]
            for w,b in ws.items():
                c=b['close'].values
                idx=np.arange(0,len(c)-H,H)
                rr.append(c[idx+H]/c[idx]-1)
            rr=np.concatenate(rr); drift[(coin,H)]=(rr.mean(),rr.std())
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b['close'].values; n=len(c)
            ph=b['high'].shift(1).rolling(6).max()
            rng=(b['high']-b['low']).shift(1).rolling(30).mean()
            vr=b['volume']/b['volume'].shift(1).rolling(30).mean()
            depth=(b['close']-ph)/rng
            raw=b[col] if col in b else pd.Series(np.nan,index=b.index)
            ts=pd.to_datetime(b['timestamp'])
            seen=set()
            for t in range(n):
                if not (depth.iloc[t]>0): continue
                cell=t//3
                if cell in seen: continue
                seen.add(cell)
                r={'coin':coin,'w':w,'t':t,'day':ts.iloc[t].normalize(),'year':ts.iloc[t].year,
                   'depth':depth.iloc[t],'vr':vr.iloc[t],'raw':raw.iloc[t],'fc':b['forecast'].iloc[t],
                   'trend':b['regime_trend'].iloc[t],'agit':b['regime_agitation'].iloc[t]}
                for H in (1,3,6,12):
                    if t+H<n:
                        r['u%d'%H]=c[t+H]/c[t]-1-drift[(coin,H)][0]
                        r['tot%d'%H]=c[t+H]/c[t]-1
                rows.append(r)
    d=pd.DataFrame(rows)
    def st(g,k='u3'):
        g=g.dropna(subset=[k])
        if len(g)<5: return pd.Series({'n':len(g)})
        dev=g.groupby('day')[k].sum(); D=len(dev)
        se=np.sqrt(D/(D-1)*(dev**2).sum())/len(g)
        return pd.Series({'n':len(g),'days':D,'mean%':g[k].mean()*100,'t':g[k].mean()/se})
    out={}
    out['all_by_h']=pd.DataFrame({k:st(d,k) for k in ['u1','u3','u6','u12']}).T
    out['by_coin']=d.groupby('coin').apply(st)
    out['by_year']=d.groupby('year').apply(st)
    out['by_trend']=d.groupby('trend').apply(st)
    out['by_agit']=d.groupby('agit').apply(st)
    out['by_regime']=d.groupby(['trend','agit']).apply(st)
    d['dq']=pd.qcut(d['depth'],3,labels=['d_lo','d_mid','d_hi'])
    d['vq']=pd.qcut(d['vr'],3,labels=['v_lo','v_mid','v_hi'])
    out['depth_x_vol_u3']=d.groupby(['dq','vq']).apply(st)
    out['depth_x_vol_u12']=d.groupby(['dq','vq']).apply(lambda g: st(g,'u12'))
    d['rq']=pd.qcut(d['depth']*d['vr'],5,labels=False,duplicates='drop')
    out['prod_quint_u3']=d.groupby('rq').apply(st)
    out['prod_quint_u12']=d.groupby('rq').apply(lambda g: st(g,'u12'))
    out['fc_pos_u3']=d.groupby(d['fc']>0).apply(st)
    return out
