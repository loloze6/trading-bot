import numpy as np, pandas as pd
from scipy import stats

def ols_cl(y, X, cl):
    X = np.column_stack([np.ones(len(y)), X]); n, k = X.shape
    XtXi = np.linalg.inv(X.T @ X); b = XtXi @ X.T @ y; e = y - X @ b
    meat = np.zeros((k, k)); G = 0
    for g in np.unique(cl):
        m = cl == g; s = X[m].T @ e[m]; meat += np.outer(s, s); G += 1
    V = XtXi @ meat @ XtXi * (G/(G-1)) * ((n-1)/(n-k))
    return b[1:] / np.sqrt(np.diag(V))[1:]

def explore(data):
    out = {}
    LH = 'debug_info.components.swings_spanned.last_history_value'
    PP = 'debug_info.components.swings_spanned.post_pipeline_value'
    rows = []
    for coin, wins in data['bars'].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b['ts'] = pd.to_datetime(b['timestamp']); c = b['close']
            b['r1'] = c.pct_change()
            b['ret20'] = c / c.shift(20) - 1
            b['vol20'] = b['r1'].rolling(20).std()
            b['vol60'] = b['r1'].rolling(60).std()
            b['volratio'] = b['vol20'] / b['vol60']
            b['ret5'] = c / c.shift(5) - 1
            b['ret60'] = c / c.shift(60) - 1
            b['sc60'] = b['ret60'] / (b['vol60'] * np.sqrt(60))
            b['lh_z'] = (b[LH] - b[LH].rolling(60, min_periods=20).mean()) / b[LH].rolling(60, min_periods=20).std()
            b['pos'] = b['postRebalance_current_allocation']
            b['nr1'] = c.shift(-1) / c - 1
            for h in [1, 5, 10]:
                b[f'f{h}'] = c.shift(-h) / c - 1
            b['coin'] = coin; b['w'] = w; b['i'] = np.arange(len(b))
            b['inreg'] = (b['regime_trend'] == 'rising') & (b['regime_agitation'] == 'calm')
            b['day'] = b['ts'].dt.floor('D').astype('int64') // 86400_000_000_000
            b['year'] = b['ts'].dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    res = []
    for h in [1, 5, 10]:
        G = B[(B['i'] % h == 0) & B[f'f{h}'].notna()].groupby('coin')[f'f{h}'].mean()
        S = B[(B['i'] % h == 0) & B['inreg'] & B[LH].notna() & B[f'f{h}'].notna()].copy()
        S['ex'] = S[f'f{h}'] - S['coin'].map(G)
        specs = {'raw+ret20': [LH, 'ret20'], 'pp+ret20': [PP, 'ret20'], 'lhz+ret20': ['lh_z', 'ret20'],
                 'ret20 alone': ['ret20'], 'vol20+ret20': ['vol20', 'ret20'], 'volratio+ret20': ['volratio', 'ret20'],
                 'ret5 alone': ['ret5'], 'sc60 alone': ['sc60'], 'pp alone': [PP]}
        for nm, cols in specs.items():
            d = S[cols + ['ex', 'day']].dropna()
            if len(d) < 20: continue
            t = ols_cl(d['ex'].values, d[cols].values, d['day'].values)
            res.append({'h': h, 'spec': nm, 'n': len(d), 't_first': t[0], 't_second': t[1] if len(t) > 1 else np.nan})
    out['clustered regressions'] = pd.DataFrame(res)
    R = B[B['inreg'] & B['nr1'].notna()].copy()
    R['gain'] = R['pos'] * R['nr1']
    cm1 = B.groupby('coin')['r1'].mean()
    R['timing'] = R['gain'] - R['pos'] * R['coin'].map(cm1)
    gs = R['gain'].sort_values(ascending=False)
    cut = gs.index[:20]
    Rx = R.drop(cut)
    out['without top 20 coin-days'] = pd.Series({'n': len(Rx), 'gain_bps': Rx['gain'].mean()*1e4,
        'timing_bps': Rx['timing'].mean()*1e4, 'timing_t': Rx['timing'].mean()/Rx['timing'].std()*np.sqrt(len(Rx)),
        'hold_bps': Rx['nr1'].mean()*1e4})
    out['top 20 coin-days by coin/year'] = R.loc[cut].groupby(['coin', 'year']).size()
    out['top 20: mean pp, mean ret20, mean volratio'] = R.loc[cut][[PP, 'ret20', 'volratio', 'nr1']].mean()
    R['ppq'] = pd.qcut(R[PP].rank(method='first'), 4, labels=False)
    out['daily by pp quartile'] = R.groupby('ppq').agg(n=('nr1', 'size'), pp=(PP, 'mean'), nr1_bps=('nr1', lambda s: s.mean()*1e4),
                                                    gain_bps=('gain', lambda s: s.mean()*1e4), ret20=('ret20', 'mean'))
    R['vrq'] = pd.qcut(R['volratio'], 4, labels=False)
    out['daily by vol20/vol60 quartile'] = R.groupby('vrq').agg(n=('nr1', 'size'), vr=('volratio', 'mean'), nr1_bps=('nr1', lambda s: s.mean()*1e4))
    out['pp-quartile effect excl 2020'] = R[R['year'] != 2020].groupby('ppq')['nr1'].agg(['size', 'mean'])
    return out
