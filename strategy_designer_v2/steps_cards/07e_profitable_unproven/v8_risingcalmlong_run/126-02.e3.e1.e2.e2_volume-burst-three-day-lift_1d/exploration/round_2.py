def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, ws in data['bars'].items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b['day'] = pd.to_datetime(b['timestamp'], utc=True).dt.floor('D')
            c = b['close']
            for h in [1, 3, 5, 10]:
                b['f%d' % h] = c.shift(-h) / c - 1
            b['up'] = c / c.shift(1) - 1
            v = b['volume']
            b['vx'] = v / v.shift(1).rolling(30, min_periods=20).mean() - 1
            b['rc'] = (b['regime_trend'] == 'rising') & (b['regime_agitation'] == 'calm')
            b['coin'] = coin; b['win'] = w; b['i'] = np.arange(len(b))
            b['year'] = b['day'].dt.year
            rows.append(b[['day', 'coin', 'win', 'year', 'i', 'f1', 'f3', 'f5', 'f10', 'up', 'vx', 'rc']])
    A = pd.concat(rows, ignore_index=True)
    out = {}

    def tcl(g):
        dd = g.groupby('day')['ex'].sum()
        if len(dd) < 3:
            return np.nan
        return g.ex.mean() / (dd.std() * np.sqrt(len(dd)) / len(g))

    res = []; res_coin = []; res_year = []; res_noeth = []
    for h in [1, 3, 5, 10]:
        f = 'f%d' % h
        G = A[(A.i % h == 0) & A[f].notna()].copy()
        G['ex'] = G[f] - G.coin.map(G.groupby('coin')[f].mean())
        C = G[G.rc & (G.up > 0) & G.vx.notna()].copy()
        C['vb'] = pd.cut(C.vx, [-10, 0, 0.5, 1.0, 100], labels=['<=0', '0-0.5', '0.5-1', '>1'])
        for k, g in C.groupby('vb', observed=True):
            res.append({'h': h, 'vbin': k, 'n': len(g), 'days': g.day.nunique(),
                        'ex_pct': g.ex.mean() * 100, 't': tcl(g)})
        H = C[C.vx > 0]
        for k, g in H.groupby('coin'):
            res_coin.append({'h': h, 'coin': k, 'n': len(g), 'ex_pct': g.ex.mean() * 100})
        for k, g in H.groupby('year'):
            res_year.append({'h': h, 'year': k, 'n': len(g), 'ex_pct': g.ex.mean() * 100})
        g = H[H.coin != 'ETHUSD']
        res_noeth.append({'h': h, 'n': len(g), 'ex_pct': g.ex.mean() * 100, 't': tcl(g)})
        # rank correlation of vx with ex among heavy
        if h in (1, 5):
            out['spearman_vx_ex_heavy_h%d' % h] = float(H[['vx', 'ex']].corr(method='spearman').iloc[0, 1])
        # up-size split among heavy
        if h in (1, 5):
            H2 = H.copy()
            H2['ub'] = np.where(H2.up > H2.up.median(), 'big_up', 'small_up')
            out['heavy_by_upsize_h%d' % h] = H2.groupby('ub').apply(
                lambda g: pd.Series({'n': len(g), 'ex_pct': g.ex.mean() * 100, 't': tcl(g)}))
    out['vbin'] = pd.DataFrame(res)
    out['heavy_coin'] = pd.DataFrame(res_coin).pivot(index='coin', columns='h', values='ex_pct')
    out['heavy_coin_n'] = pd.DataFrame(res_coin).pivot(index='coin', columns='h', values='n')
    out['heavy_year'] = pd.DataFrame(res_year).pivot(index='year', columns='h', values='ex_pct')
    out['heavy_noeth'] = pd.DataFrame(res_noeth)
    return out
