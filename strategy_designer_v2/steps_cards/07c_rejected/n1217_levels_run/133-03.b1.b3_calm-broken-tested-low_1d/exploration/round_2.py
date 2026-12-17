import numpy as np, pandas as pd

def _levels(df):
    lo = df['low'].values; cl = df['close'].values; n = len(df)
    piv = np.zeros(n, bool)
    for i in range(2, n-2):
        if lo[i] <= lo[i-2:i+3].min():
            piv[i] = True
    cnt = np.full(n, np.nan); depth = np.full(n, np.nan); age = np.full(n, np.nan)
    for t in range(n):
        idx = [i for i in range(max(0, t-90), t-2) if piv[i]]
        if len(idx) == 0:
            cnt[t] = 0; continue
        lv = lo[idx]
        above = lv[lv >= cl[t]]
        if len(above) == 0:
            cnt[t] = 0; continue
        L = above.min()
        cnt[t] = np.sum(np.abs(lv - L) / L <= 0.02)
        depth[t] = (L - cl[t]) / L * 100
        k = 0
        while t-k-1 >= 0 and cl[t-k-1] < L:
            k += 1
        age[t] = k
    return cnt, depth, age

def explore(data):
    rows = []
    for coin, wins in data['bars'].items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            cnt, depth, age = _levels(df)
            cl = df['close'].values; n = len(df)
            for h in [5, 10, 20]:
                for p in range(0, n - h, h):
                    rows.append(dict(coin=coin, wint=int(w[1:]), h=h, ret=cl[p+h]/cl[p]-1,
                                     cnt=cnt[p], depth=depth[p], age=age[p],
                                     ag=df['regime_agitation'].iloc[p], tr=df['regime_trend'].iloc[p]))
    R = pd.DataFrame(rows)
    R['drift'] = R.groupby(['coin', 'h'])['ret'].transform('mean')
    R['exs'] = -(R['ret'] - R['drift'])

    def summ(g):
        x = g['exs']
        return pd.Series({'n': len(x), 'mean%': 100*x.mean(), 'median%': 100*x.median(),
                          't': x.mean()/(x.std()/np.sqrt(len(x))) if len(x) > 2 else np.nan,
                          'share>0': (x > 0).mean()})
    out = {}
    b = R[R.cnt >= 1].copy()
    b['dbin'] = pd.cut(b['depth'], [-0.01, 2, 5, 10, 100], labels=['0-2', '2-5', '5-10', '10+'])
    b['abin'] = pd.cut(b['age'], [-0.5, 0.5, 3.5, 10.5, 1000], labels=['0', '1-3', '4-10', '11+'])
    b['cb'] = pd.cut(b['cnt'], [0.5, 1.5, 2.5, 100], labels=['1', '2', '3+'])
    out['calm_broken_by_h_depth'] = b[b.ag == 'calm'].groupby(['h', 'dbin']).apply(summ).round(2)
    out['calm_broken_by_h_age'] = b[b.ag == 'calm'].groupby(['h', 'abin']).apply(summ).round(2)
    out['calm_broken_by_h_count'] = b[b.ag == 'calm'].groupby(['h', 'cb']).apply(summ).round(2)
    out['agit_broken_by_h_count'] = b[b.ag == 'agitated'].groupby(['h', 'cb']).apply(summ).round(2)
    out['agit_broken_by_h_depth'] = b[b.ag == 'agitated'].groupby(['h', 'dbin']).apply(summ).round(2)
    c10 = b[(b.ag == 'calm') & (b.h == 10)]
    out['calm_broken_h10_by_window'] = c10.groupby('wint').apply(summ).round(2)
    out['calm_broken_h10_by_coin'] = c10.groupby('coin').apply(summ).round(2)
    out['calm_broken_h10_by_trend'] = c10.groupby('tr').apply(summ).round(2)
    out['calm_nobreak_by_h'] = R[(R.ag == 'calm') & (R.cnt == 0)].groupby('h').apply(summ).round(2)
    return out
