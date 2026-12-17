def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b['close'].values.astype(float); n = len(b)
            lo = b['low'].values.astype(float); hi = b['high'].values.astype(float)
            r1 = np.r_[np.nan, c[1:]/c[:-1]-1]
            vol20 = pd.Series(r1).rolling(20).std().values
            for t in range(0, n, 5):
                if t < 20 or t+5 >= n: continue
                lo20 = lo[t-19:t+1].min(); hi20 = hi[t-19:t+1].max()
                rows.append({'coin': coin, 'w': w, 'day': str(pd.Timestamp(b['timestamp'].iloc[t]).date()),
                             'yr': pd.Timestamp(b['timestamp'].iloc[t]).year,
                             'trend': b['regime_trend'].iloc[t], 'agit': b['regime_agitation'].iloc[t],
                             'ret5': c[t]/c[t-5]-1, 'ret20': c[t]/c[t-20]-1, 'vol20': vol20[t],
                             'pos20': (c[t]-lo20)/(hi20-lo20) if hi20 > lo20 else np.nan,
                             'fwd5': c[t+5]/c[t]-1})
    g = pd.DataFrame(rows)
    g['x5'] = g.fwd5 - g.coin.map(g.groupby('coin').fwd5.mean())
    g['z5'] = g.ret5/(g.vol20*np.sqrt(5)); g['z20'] = g.ret20/(g.vol20*np.sqrt(20))
    g['reg'] = g.trend + '_' + g.agit
    def ct(s, d):
        x = pd.DataFrame({'x': s, 'd': d}).dropna().groupby('d').x.sum()
        tot = len(pd.DataFrame({'x': s}).dropna())
        if tot < 5: return np.nan
        m = s.dropna().mean(); dev = (pd.DataFrame({'x': s - m, 'd': d}).dropna().groupby('d').x.sum())
        G = len(dev); se = np.sqrt((dev**2).sum()*G/(G-1))/tot
        return m/se
    out = {}
    res = []
    for reg, sub in g.groupby('reg'):
        sub = sub.dropna(subset=['z5', 'x5'])
        if len(sub) < 30: continue
        for col in ['z5', 'z20', 'pos20']:
            s2 = sub.dropna(subset=[col])
            r, p = stats.spearmanr(s2[col], s2.x5)
            sl = np.polyfit(s2[col], s2.x5, 1)[0]
            res.append({'reg': reg, 'var': col, 'n': len(s2), 'rho': r, 'p': p, 'slope%': 100*sl})
    out['grid: x5 vs past-move, by regime'] = pd.DataFrame(res).set_index(['reg', 'var'])
    res = []
    for reg, sub in g.groupby('reg'):
        sub = sub.dropna(subset=['z5', 'x5'])
        if len(sub) < 30: continue
        q = pd.qcut(sub.z5.rank(method='first'), 3, labels=['low', 'mid', 'high'])
        for lab in ['low', 'high']:
            s = sub[q == lab]
            res.append({'reg': reg, 'tercile': lab, 'n': len(s), 'mean%': 100*s.x5.mean(),
                        'median%': 100*s.x5.median(), 't_clu': ct(s.x5, s.day),
                        'share_w_pos': (s.groupby('w').x5.mean() > 0).mean(), 'nw': s.w.nunique()})
    out['z5 terciles low/high by regime'] = pd.DataFrame(res).set_index(['reg', 'tercile'])
    fc = g[g.reg == 'falling_calm'].dropna(subset=['z5'])
    out['falling_calm x5 by year'] = fc.groupby('yr').x5.agg(['mean', 'count'])
    out['falling_calm overall'] = pd.Series({'mean%': 100*fc.x5.mean(), 't_clu': ct(fc.x5, fc.day), 'n': len(fc),
                                             'median%': 100*fc.x5.median()})
    ca = g[g.reg == 'choppy_agitated'].dropna(subset=['pos20'])
    ca['pq'] = pd.qcut(ca.pos20.rank(method='first'), 3, labels=['nearlow', 'mid', 'nearhigh'])
    out['choppy_agitated x5 by 20d range position'] = ca.groupby('pq', observed=True).x5.agg(['mean', 'median', 'count'])
    d = pd.concat([dd.assign(coin=c, w=w) for c, ws in data['days'].items() for w, dd in ws.items()])
    d = d.dropna(subset=['book_return'])
    bd = d.groupby('day').book_return.mean()
    out['book daily: top/bottom 1% share of total'] = pd.Series({
        'sum': bd.sum(), 'top1%sum': bd[bd >= bd.quantile(0.99)].sum(), 'bot1%sum': bd[bd <= bd.quantile(0.01)].sum(),
        'n': len(bd)})
    return out
