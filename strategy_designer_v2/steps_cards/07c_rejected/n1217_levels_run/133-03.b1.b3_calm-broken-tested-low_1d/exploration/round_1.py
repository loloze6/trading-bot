import numpy as np, pandas as pd
from scipy import stats

def _levels(df):
    lo = df['low'].values; cl = df['close'].values; n = len(df)
    piv = np.zeros(n, bool)
    for i in range(2, n-2):
        if lo[i] <= lo[i-2:i+3].min():
            piv[i] = True
    cnt = np.full(n, np.nan); depth = np.full(n, np.nan); fresh = np.zeros(n, bool)
    for t in range(n):
        idx = [i for i in range(max(0, t-90), t-2) if piv[i]]
        if len(idx) == 0:
            cnt[t] = 0; continue
        lv = lo[idx]
        above = lv[lv >= cl[t]]
        if len(above) == 0:
            cnt[t] = 0; continue
        L = above.min()
        c = np.sum(np.abs(lv - L) / L <= 0.02)
        cnt[t] = c; depth[t] = (L - cl[t]) / L * 100
        if t > 0 and cl[t-1] >= L * 0.98:
            fresh[t] = True
    return cnt, depth, fresh

def explore(data):
    H = [1, 3, 5, 10, 20]
    rows = []
    for coin, wins in data['bars'].items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            cnt, depth, fresh = _levels(df)
            cl = df['close'].values; n = len(df)
            for h in H:
                for p in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, day=p, wint=int(w[1:]),
                                     ret=cl[p+h]/cl[p]-1, cnt=cnt[p], depth=depth[p], fresh=fresh[p],
                                     ag=df['regime_agitation'].iloc[p], tr=df['regime_trend'].iloc[p],
                                     fc=df['forecast'].iloc[p], ts=df['timestamp'].iloc[p]))
    R = pd.DataFrame(rows)
    R['drift'] = R.groupby(['coin', 'h'])['ret'].transform('mean')
    R['ex_short'] = -(R['ret'] - R['drift'])
    R['bucket'] = pd.cut(R['cnt'], [-0.5, 0.5, 1.5, 2.5, 3.5, 100], labels=['none', '1', '2', '3', '4+'])
    out = {}

    def summ(g):
        x = g['ex_short']
        t = x.mean() / (x.std() / np.sqrt(len(x))) if len(x) > 2 else np.nan
        return pd.Series({'n': len(x), 'mean_ex_short_%': 100 * x.mean(), 't': t})

    calm = R[R.ag == 'calm']
    out['calm_by_h_bucket'] = calm.groupby(['h', 'bucket']).apply(summ).unstack('bucket')['mean_ex_short_%'].round(2)
    out['calm_by_h_bucket_t'] = calm.groupby(['h', 'bucket']).apply(summ).unstack('bucket')['t'].round(2)
    out['agit_by_h_bucket'] = R[R.ag == 'agitated'].groupby(['h', 'bucket']).apply(summ).unstack('bucket')['mean_ex_short_%'].round(2)
    s = calm[(calm.cnt >= 3)]
    out['calm3_by_h_trend'] = s.groupby(['h', 'tr']).apply(summ).round(2)
    out['calm3_fresh_vs_not_h5'] = s[s.h == 5].groupby('fresh').apply(summ).round(2)
    out['calm_broken_any_fresh_by_bucket_h5'] = calm[(calm.h == 5) & calm.fresh].groupby('bucket').apply(summ).round(2)
    s5 = s[s.h == 5]
    out['calm3_h5_by_window'] = s5.groupby('wint').apply(summ).round(2)
    out['calm3_h5_by_coin'] = s5.groupby('coin').apply(summ).round(2)
    s5d = s5.dropna(subset=['depth']).copy()
    s5d['dq'] = pd.qcut(s5d['depth'], 4, duplicates='drop')
    out['calm3_h5_by_depth_q'] = s5d.groupby('dq').apply(summ).round(2)
    fc = R[(R.h == 5) & (R.fc < 0)]
    out['fc_neg_h5_by_trend'] = fc.groupby('tr').apply(summ).round(2)
    out['fc_neg_by_h'] = R[R.fc < 0].groupby('h').apply(summ).round(2)
    return out
