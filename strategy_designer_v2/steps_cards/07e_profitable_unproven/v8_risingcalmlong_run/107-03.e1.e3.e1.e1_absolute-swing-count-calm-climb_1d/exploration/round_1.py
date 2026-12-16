import numpy as np, pandas as pd
from scipy import stats

def explore(data):
    out = {}
    LH = 'debug_info.components.swings_spanned.last_history_value'
    PP = 'debug_info.components.swings_spanned.post_pipeline_value'
    rows = []
    daily = []
    for coin, wins in data['bars'].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b['ts'] = pd.to_datetime(b['timestamp'])
            c = b['close']
            b['r1'] = c.pct_change()
            b['up'] = (b['r1'] > 0).astype(float)
            b['upshare20'] = b['up'].rolling(20).mean()
            b['ret20'] = c / c.shift(20) - 1
            b['pos'] = b['postRebalance_current_allocation']
            b['nr1'] = c.shift(-1) / c - 1
            for h in [1, 3, 5, 10, 20]:
                b[f'f{h}'] = c.shift(-h) / c - 1
            b['coin'] = coin; b['w'] = w; b['i'] = np.arange(len(b))
            b['inreg'] = (b['regime_trend'] == 'rising') & (b['regime_agitation'] == 'calm')
            b['year'] = b['ts'].dt.year
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    # coin mean daily and h-bar returns over all windows (grid)
    cm1 = B.groupby('coin')['r1'].mean()
    B['gain'] = B['pos'] * B['nr1']
    B['mkt'] = B['pos'] * B['coin'].map(cm1)
    B['timing'] = B['gain'] - B['mkt']
    R = B[B['inreg'] & B['nr1'].notna()]
    out['regime coin-days, mean pos, mean gain bps, mkt bps, timing bps'] = pd.Series({
        'n': len(R), 'pos': R['pos'].mean(), 'gain': R['gain'].mean()*1e4,
        'mkt': R['mkt'].mean()*1e4, 'timing': R['timing'].mean()*1e4,
        'timing_t': R['timing'].mean()/R['timing'].std()*np.sqrt(len(R)),
        'hold_inreg_bps': R['nr1'].mean()*1e4, 'coin_alldays_bps': B['nr1'].mean()*1e4})
    g = R.groupby('coin').agg(n=('gain','size'), gain=('gain','sum'), mkt=('mkt','sum'), timing=('timing','sum'), hold=('nr1','mean'))
    g['hold'] *= 1e4
    out['by coin (sums of p*r)'] = g
    out['by window'] = R.groupby('w').agg(n=('gain','size'), gain=('gain','sum'), mkt=('mkt','sum'), timing=('timing','sum'))
    out['by year'] = R.groupby('year').agg(n=('gain','size'), gain=('gain','sum'), timing=('timing','sum'), hold=('nr1','mean'))
    # top trades share
    gs = R['gain'].sort_values(ascending=False)
    out['share of total gain from top 20 coin-days'] = float(gs.head(20).sum() / gs.sum())
    # signal tests on regime bars, grid per window
    res = []
    for h in [1, 3, 5, 10, 20]:
        S = B[(B['i'] % h == 0) & B['inreg'] & B[LH].notna() & B[f'f{h}'].notna()].copy()
        # coin mean h return over grid all windows
        G = B[(B['i'] % h == 0) & B[f'f{h}'].notna()].groupby('coin')[f'f{h}'].mean()
        S['ex'] = S[f'f{h}'] - S['coin'].map(G)
        for var in [LH, PP, 'upshare20', 'ret20', 'pos']:
            d = S[[var, 'ex']].dropna()
            if len(d) > 10:
                lr = stats.linregress(d[var], d['ex'])
                res.append({'h': h, 'var': var.split('.')[-1], 'n': len(d), 'slope_t': lr.slope/lr.stderr, 'corr': lr.rvalue,
                            'mean_ex_bps': d['ex'].mean()*1e4, 'mean_ex_t': d['ex'].mean()/d['ex'].std()*np.sqrt(len(d))})
    out['univariate on regime grid'] = pd.DataFrame(res)
    # quintiles of raw value at h=5 and h=20
    for h in [5, 20]:
        S = B[(B['i'] % h == 0) & B['inreg'] & B[LH].notna() & B[f'f{h}'].notna()].copy()
        G = B[(B['i'] % h == 0) & B[f'f{h}'].notna()].groupby('coin')[f'f{h}'].mean()
        S['ex'] = S[f'f{h}'] - S['coin'].map(G)
        S['q'] = pd.qcut(S[LH], 5, labels=False, duplicates='drop')
        out[f'quintiles raw h{h}'] = S.groupby('q').agg(n=('ex','size'), x=(LH,'mean'), ex=('ex','mean'), tot=(f'f{h}','mean'))
        S['qp'] = pd.qcut(S[PP].rank(method='first'), 5, labels=False)
        out[f'quintiles standardised h{h}'] = S.groupby('qp').agg(n=('ex','size'), x=(PP,'mean'), ex=('ex','mean'), tot=(f'f{h}','mean'))
    # gain by position size buckets and by being in vs out
    R2 = R.copy()
    R2['held'] = R2['pos'].abs() > 1e-6
    out['in vs out of position, regime days'] = R2.groupby('held').agg(n=('nr1','size'), next_ret_bps=('nr1', lambda s: s.mean()*1e4))
    return out
