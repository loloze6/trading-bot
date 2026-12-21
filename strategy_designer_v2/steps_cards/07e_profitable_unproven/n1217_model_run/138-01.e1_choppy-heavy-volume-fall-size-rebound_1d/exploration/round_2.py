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
            d = pd.DataFrame({'coin': coin, 'w': w, 'i': np.arange(len(b)),
                'day': pd.to_datetime(b['timestamp']).dt.floor('D'),
                'trend': b['regime_trend'], 'agit': b['regime_agitation'],
                'r': r, 'z': r / std20, 'vr': vr,
                'pos': b['postRebalance_current_allocation'].astype(float)})
            for h in [1, 2, 3]:
                d[f'f{h}'] = c.shift(-h) / c - 1
            rows.append(d)
    A = pd.concat(rows, ignore_index=True)
    cm = {h: A[A['i'] % h == 0].groupby('coin')[f'f{h}'].mean() for h in [1, 2, 3]}
    out = {}
    def stat(E, col):
        x = E[col].dropna(); Ed = E.loc[x.index]; n = len(x)
        if n < 5: return pd.Series({'n': n})
        m = x.mean(); S = (x - m).groupby(Ed['day']).sum()
        se = np.sqrt((S ** 2).sum()) / n
        return pd.Series({'n': n, 'days': Ed['day'].nunique(), 'mean%': m * 100, 't': m / se})
    def reg(E, cols, y):
        X = np.column_stack([np.ones(len(E))] + [E[c].values for c in cols])
        yv = E[y].values
        beta, *_ = np.linalg.lstsq(X, yv, rcond=None); res = yv - X @ beta
        XtX = np.linalg.inv(X.T @ X); meat = np.zeros((X.shape[1],) * 2)
        for _, idx in E.groupby('day').indices.items():
            sv = X[idx].T @ res[idx]; meat += np.outer(sv, sv)
        se = np.sqrt(np.diag(XtX @ meat @ XtX))
        return pd.DataFrame({'coef': beta, 't': beta / se}, index=['c'] + cols)
    for h in [1, 2, 3]:
        E = A[(A['r'] < 0) & (A['trend'] == 'choppy') & A['z'].notna() & A['vr'].notna() & A[f'f{h}'].notna()].copy()
        E['cell'] = E['i'] // h
        E = E.sort_values('i').groupby(['coin', 'w', 'cell'], as_index=False).first()
        E['ex'] = E[f'f{h}'] - E['coin'].map(cm[h])
        E['fall'] = -E['z']; E['lv'] = np.log(E['vr'].clip(lower=0.05))
        E['fxv'] = E['fall'] * E['vr']
        E['vq'] = pd.qcut(E['vr'], 5, labels=False)
        res = []
        for q, G in E.groupby('vq'):
            s = stat(G, 'ex'); s['vr_med'] = G['vr'].median(); s['vq'] = q; res.append(s)
        out[f'choppy down h{h} by vol-ratio quintile'] = pd.DataFrame(res).round(3)
        out[f'choppy down h{h} reg ex ~ lv'] = reg(E, ['lv'], 'ex').round(4)
        out[f'choppy down h{h} reg ex ~ fall*vr'] = reg(E, ['fxv'], 'ex').round(4)
        H = E[E['vr'] >= 1.5]
        out[f'choppy heavy h{h} reg ex ~ fall + lv'] = reg(H, ['fall', 'lv'], 'ex').round(4)
        if h == 2:
            res = []
            for k, G in H.groupby(H['w']):
                pass
            H2 = H.copy(); H2['year'] = H2['day'].dt.year
            res = []
            for y, G in H2.groupby('year'):
                s = stat(G, 'ex'); s['year'] = y; res.append(s)
            out['choppy heavy h2 by year'] = pd.DataFrame(res).round(3)
            res = []
            for cn, G in H2.groupby('coin'):
                s = stat(G, 'ex'); s['coin'] = cn; res.append(s)
            out['choppy heavy h2 by coin'] = pd.DataFrame(res).round(3)
    # all down days, all trends, h2: vol-ratio grading
    E = A[(A['r'] < 0) & A['vr'].notna() & A['f2'].notna() & A['trend'].isin(['choppy','rising','falling'])].copy()
    E['cell'] = E['i'] // 2
    E = E.sort_values('i').groupby(['coin', 'w', 'cell', 'trend'], as_index=False).first()
    E['ex'] = E['f2'] - E['coin'].map(cm[2]); E['lv'] = np.log(E['vr'].clip(lower=0.05))
    res = []
    for tr, G in E.groupby('trend'):
        rr = reg(G, ['lv'], 'ex'); res.append(pd.Series({'trend': tr, 'n': len(G), 'slope': rr.loc['lv','coef'], 't': rr.loc['lv','t']}))
    out['down h2 slope on log vol ratio by trend'] = pd.DataFrame(res).round(4)
    return out
