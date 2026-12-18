def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data['bars'].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b['close'].astype(float); v = b['volume'].astype(float)
            r = c.pct_change()
            std20 = r.rolling(20).std()
            vr = v / v.shift(1).rolling(20).mean()
            pv = b['postRebalance_total_value'].astype(float)
            d = pd.DataFrame({
                'coin': coin, 'w': w, 'i': np.arange(len(b)),
                'day': pd.to_datetime(b['timestamp']).dt.floor('D'),
                'trend': b['regime_trend'], 'agit': b['regime_agitation'],
                'pos': b['postRebalance_current_allocation'].astype(float),
                'fbook': pv.shift(-1) / pv - 1, 'fcoin': c.shift(-1) / c - 1,
                'r': r, 'z': r / std20, 'vr': vr})
            for h in [1, 2, 3, 5]:
                d[f'f{h}'] = c.shift(-h) / c - 1
            d['year'] = d['day'].dt.year
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    out = {}
    # coin mean h returns on grid
    cm = {}
    for h in [1, 2, 3, 5]:
        g = A[(A['i'] % h == 0)]
        cm[h] = g.groupby('coin')[f'f{h}'].mean()
    # book on choppy days
    B = A[(A['trend'] == 'choppy') & A['fbook'].notna()].copy()
    B['mkt'] = B['pos'] * B['coin'].map(cm[1])
    daily = B.groupby('day').agg(book=('fbook', 'mean'), hold=('fcoin', 'mean'), mkt=('mkt', 'mean'))
    nd = len(daily)
    out['book days, mean book bps, mean mkt part bps, mean hold bps'] = pd.Series({
        'days': nd, 'book_bps': daily['book'].mean() * 1e4, 'mkt_bps': daily['mkt'].mean() * 1e4,
        'hold_bps': daily['hold'].mean() * 1e4,
        'sharpe': daily['book'].mean() / daily['book'].std() * np.sqrt(365)})
    B['ncoins'] = B.groupby('day')['coin'].transform('count')
    B['contrib'] = B['fbook'] / B['ncoins'] / nd * 1e4
    out['contrib bps/day by coin'] = B.groupby('coin')['contrib'].sum().round(2)
    out['contrib bps/day by window'] = B.groupby('w')['contrib'].sum().round(2)
    out['contrib bps/day by agitation'] = B.groupby('agit')['contrib'].sum().round(2)
    # trades concentration
    T = pd.concat([t.assign(coin=c) for c, ws in data['trades'].items() for t in ws.values()], ignore_index=True)
    p = T['net_profit_loss_percent'].astype(float).sort_values(ascending=False)
    out['trades: n, total, top5, top10, top20 share'] = pd.Series({
        'n': len(p), 'total': p.sum(), 'top5': p.head(5).sum() / p.sum(),
        'top10': p.head(10).sum() / p.sum(), 'top20': p.head(20).sum() / p.sum(),
        'win_rate': (p > 0).mean()})

    def stat(E, col):
        x = E[col].dropna(); Ed = E.loc[x.index]
        n = len(x)
        if n < 5: return pd.Series({'n': n})
        m = x.mean()
        S = (x - m).groupby(Ed['day']).sum()
        se = np.sqrt((S ** 2).sum()) / n
        return pd.Series({'n': n, 'days': Ed['day'].nunique(), 'mean%': m * 100, 't': m / se})

    # events: down days, first per h-cell
    res = []
    for h in [1, 2, 3, 5]:
        E = A[(A['r'] < 0) & A['z'].notna() & A['vr'].notna() & A[f'f{h}'].notna()].copy()
        E['cell'] = E['i'] // h
        E['grp'] = np.where(E['vr'] >= 1.5, 'heavy', np.where(E['vr'] < 1.0, 'quiet', 'mid'))
        E = E.sort_values('i').groupby(['coin', 'w', 'cell', 'grp', 'trend'], as_index=False).first()
        E['ex'] = E[f'f{h}'] - E['coin'].map(cm[h])
        for tr in ['choppy', 'falling', 'rising']:
            for g in ['heavy', 'mid', 'quiet']:
                s = stat(E[(E['trend'] == tr) & (E['grp'] == g)], 'ex')
                s['h'] = h; s['trend'] = tr; s['vol'] = g
                res.append(s)
    out['excess after down days by h, trend, volume'] = pd.DataFrame(res).round(3)
    # choppy h=2 grading: z terciles x volume group, and agitation
    h = 2
    E = A[(A['r'] < 0) & (A['trend'] == 'choppy') & A['z'].notna() & A['vr'].notna() & A['f2'].notna()].copy()
    E['cell'] = E['i'] // h
    E = E.sort_values('i').groupby(['coin', 'w', 'cell'], as_index=False).first()
    E['ex'] = E['f2'] - E['coin'].map(cm[2])
    E['zq'] = pd.qcut(-E['z'], 3, labels=['small', 'med', 'large'])
    E['vq'] = pd.cut(E['vr'], [0, 1, 1.5, 2.5, 1e9], labels=['<1', '1-1.5', '1.5-2.5', '>2.5'])
    res = []
    for (zq, vq), G in E.groupby(['zq', 'vq'], observed=True):
        s = stat(G, 'ex'); s['fall'] = zq; s['vol'] = vq; res.append(s)
    out['choppy h2 fall tercile x vol'] = pd.DataFrame(res).round(3)
    res = []
    for (ag, hv), G in E.groupby(['agit', E['vr'] >= 1.5]):
        s = stat(G, 'ex'); s['agit'] = ag; s['heavy'] = hv; res.append(s)
    out['choppy h2 by agitation x heavy'] = pd.DataFrame(res).round(3)
    # regression on choppy down days
    X = pd.DataFrame({'c': 1.0, 'z': -E['z'], 'lv': np.log(E['vr'].clip(lower=0.05))})
    X['zlv'] = X['z'] * X['lv']
    y = E['ex'].values
    beta, *_ = np.linalg.lstsq(X.values, y, rcond=None)
    res_ = y - X.values @ beta
    XtX = np.linalg.inv(X.values.T @ X.values)
    meat = np.zeros((4, 4))
    for _, idx in E.groupby('day').indices.items():
        sv = X.values[idx].T @ res_[idx]; meat += np.outer(sv, sv)
    se = np.sqrt(np.diag(XtX @ meat @ XtX))
    out['choppy h2 regression ex ~ fall_z + logvr + inter'] = pd.DataFrame({'coef': beta, 't': beta / se}, index=X.columns).round(4)
    return out
