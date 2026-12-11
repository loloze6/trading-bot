def explore(data):
    import pandas as pd, numpy as np, json, ast
    from scipy import stats
    rows=[]
    def raw_of(x):
        try:
            d = x if isinstance(x, dict) else (json.loads(x) if isinstance(x,str) and x.strip().startswith('{') else None)
        except Exception:
            try: d=ast.literal_eval(x)
            except Exception: d=None
        if not isinstance(d,dict): return np.nan
        c=d.get('swing_expansion')
        if isinstance(c,dict): 
            v=c.get('last_history_value'); 
            try: return float(v)
            except: return np.nan
        return np.nan
    for coin,ws in data["bars"].items():
        for w,b in ws.items():
            b=b.reset_index(drop=True)
            c=b['close'].values; h=b['high'].values; l=b['low'].values; o=b['open'].values
            n=len(b)
            rr=(b['high']-b['low'])/b['close']
            ratio_win=rr.rolling(10).mean()/rr.rolling(90,min_periods=40).mean()-1
            raw=b['debug_info.components'].map(raw_of) if 'debug_info.components' in b else pd.Series(np.nan,index=b.index)
            sd20=pd.Series(c).pct_change().rolling(30,min_periods=15).std()
            ret1=pd.Series(c).pct_change()
            for i in range(n):
                rc = b['regime_trend'].iat[i]=='rising' and b['regime_agitation'].iat[i]=='calm'
                rng=h[i]-l[i]
                clv=(c[i]-l[i])/rng if rng>0 else np.nan
                r={'coin':coin,'w':w,'i':i,'year':pd.Timestamp(b['timestamp'].iat[i]).year,'rc':rc,
                   'fc':b['forecast'].iat[i],'raw':raw.iat[i],'ratio':ratio_win.iat[i],
                   'r1':ret1.iat[i],'clv':clv,'width_z':(rr.iat[i])/sd20.iat[i] if sd20.iat[i]>0 else np.nan,
                   'dn':c[i]<o[i]}
                for H in (1,3,5,10,15,20):
                    r[f'f{H}']=c[i+H]/c[i]-1 if i+H<n else np.nan
                    r[f'g{H}']= (i%H==0)
                rows.append(r)
    df=pd.DataFrame(rows)
    out={}
    # drift per coin per horizon on own grid over all bars
    for H in (1,3,5,10,15,20):
        m=df[df[f'g{H}']].groupby('coin')[f'f{H}'].mean()
        df[f'x{H}']=df[f'f{H}']-df['coin'].map(m)
    rc=df[df.rc]
    out['n_rc_bars_by_coin']=rc.groupby('coin').size()
    out['raw_available_share']=float(rc['raw'].notna().mean())
    rc=rc.copy(); rc['sig']=rc['raw'].fillna(rc['ratio'])
    # by horizon: quintile of sig on its grid, mean excess
    tab={}
    for H in (1,3,5,10,15,20):
        g=rc[rc[f'g{H}']].dropna(subset=['sig',f'x{H}'])
        q=pd.qcut(g['sig'],5,labels=False,duplicates='drop')
        tab[f'H{H}']=g.groupby(q)[f'x{H}'].mean()*100
        sl=stats.linregress(g['sig'],g[f'x{H}'])
        tab[f'H{H}_slope_t']=pd.Series({'t':sl.slope/sl.stderr,'n':len(g)})
    out['excess_pct_by_sig_quintile_per_H']=pd.DataFrame({k:v for k,v in tab.items() if not k.endswith('_t')})
    out['slope_t_per_H']=pd.DataFrame({k:v for k,v in tab.items() if k.endswith('_t')})
    # top sig vs rest by coin, year at H15 and H5
    for H in (5,15):
        g=rc[rc[f'g{H}']].dropna(subset=['sig',f'x{H}']).copy()
        g['hi']=g['sig']>g['sig'].median()
        out[f'H{H}_hi_minus_lo_by_coin']=g.groupby(['coin','hi'])[f'x{H}'].mean().unstack()*100
        out[f'H{H}_hi_minus_lo_by_year']=g.groupby(['year','hi'])[f'x{H}'].mean().unstack()*100
    # brief's own situation: down day, close near low, width vs swing (all rising-calm days, grid h)
    for H in (3,5,10,15):
        g=rc[rc[f'g{H}']].dropna(subset=['width_z','clv',f'x{H}']).copy()
        g['score']=np.where(g['dn'],g['width_z']*(1-g['clv']),0)
        s=g[g.score>0]
        q=pd.qcut(s['score'],4,labels=False,duplicates='drop')
        t=s.groupby(q)[f'x{H}'].agg(['mean','count']); t['mean']*=100
        out[f'brief_sit_H{H}_score_quartile']=t
        sl=stats.linregress(s['score'],s[f'x{H}'])
        out[f'brief_sit_H{H}_slope_t']=float(sl.slope/sl.stderr)
    return out
