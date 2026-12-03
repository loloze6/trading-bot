import numpy as np, pandas as pd
from scipy import stats

def _pooled_t(df, col):
    g = df.groupby('day')[col].sum()
    n = len(df)
    if n < 5: return np.nan, n, len(g)
    m = df[col].mean()
    se = np.sqrt((g**2).sum()) / n
    return m/se if se > 0 else np.nan, n, len(g)

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b['close'].astype(float).reset_index(drop=True)
            allr.append(c.pct_change().dropna())
        drift = pd.concat(allr).mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b['close'].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=30).std()
            z = r / sd
            tr60 = (c / c.shift(60) - 1) * 100
            vol30 = sd
            volmed = sd.expanding(min_periods=30).median()
            ts = pd.to_datetime(b['timestamp'])
            hi = b['high'].astype(float); lo = b['low'].astype(float); op = b['open'].astype(float)
            pos_in_range = (c - lo) / (hi - lo).replace(0, np.nan)
            d = pd.DataFrame({
                'coin': coin, 'win': w, 'pos': np.arange(len(b)),
                'day': ts.dt.floor('D'), 'wd': ts.dt.weekday, 'year': ts.dt.year,
                'z': z, 'tr60': tr60, 'agit': (vol30 > volmed).astype(float),
                'clh': pos_in_range,
                'n1': c.shift(-1)/c - 1 - drift,
                'n3': c.shift(-3)/c - 1 - 3*drift,
                'n5': c.shift(-5)/c - 1 - 5*drift,
                'raw1': c.shift(-1)/c - 1,
                'fc': b['forecast'].astype(float),
                'alloc': b['postRebalance_current_allocation'].astype(float),
            })
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D['trend'] = np.where(D.tr60 < -10, 'falling', np.where(D.tr60 > 10, 'rising', 'choppy'))
    D.loc[D.tr60.isna(), 'trend'] = 'na'
    out = {}
    zb = pd.cut(D.z, [-99, -2, -1, -0.5, 0, 0.5, 1, 2, 99])
    D['zb'] = zb
    # next-day by z bin and trend
    res = []
    for (tr, b_), g in D.dropna(subset=['n1', 'z']).groupby(['trend', 'zb'], observed=True):
        t, n, nd = _pooled_t(g, 'n1')
        res.append((tr, str(b_), n, nd, g.n1.mean()*100, t))
    out['n1_by_trend_zbin'] = pd.DataFrame(res, columns=['trend','zbin','n','days','mean%','tpool'])
    # 3-day non-overlapping grid (pos % 3 == 0) by z bin in falling
    res = []
    for h, col in [(3,'n3'),(5,'n5')]:
        G = D[(D.pos % h == 0)].dropna(subset=[col,'z'])
        for (tr, b_), g in G.groupby(['trend','zb'], observed=True):
            if tr not in ('falling','rising'): continue
            t, n, nd = _pooled_t(g, col)
            res.append((h, tr, str(b_), n, g[col].mean()*100, t))
    out['nh_by_trend_zbin'] = pd.DataFrame(res, columns=['h','trend','zbin','n','mean%','tpool'])
    # weekday in falling, next-day
    res = []
    for (tr, wd), g in D.dropna(subset=['n1']).groupby(['trend','wd']):
        if tr == 'na': continue
        t, n, nd = _pooled_t(g, 'n1')
        res.append((tr, wd, n, g.n1.mean()*100, t))
    out['n1_by_trend_weekday'] = pd.DataFrame(res, columns=['trend','wd','n','mean%','tpool'])
    # close location on up days in falling
    F = D[(D.trend=='falling') & (D.z > 0)].dropna(subset=['n1','clh'])
    F['clb'] = pd.qcut(F.clh, 4, labels=False)
    res = []
    for k, g in F.groupby('clb'):
        t, n, nd = _pooled_t(g, 'n1'); res.append((k, n, g.clh.mean(), g.n1.mean()*100, t))
    out['falling_up_by_closeloc'] = pd.DataFrame(res, columns=['q','n','clh','mean%','tpool'])
    # agitation split for falling up days
    res = []
    for (a, b_), g in D[(D.trend=='falling')].dropna(subset=['n1','z']).groupby(['agit','zb'], observed=True):
        t, n, nd = _pooled_t(g, 'n1'); res.append((a, str(b_), n, g.n1.mean()*100, t))
    out['falling_agit_zbin'] = pd.DataFrame(res, columns=['agit','zbin','n','mean%','tpool'])
    # book by year
    dd = []
    for coin, wins in data["days"].items():
        for w, x in wins.items():
            x = x.copy(); x['coin']=coin; x['win']=w; dd.append(x)
    DD = pd.concat(dd)
    DD['year'] = pd.to_datetime(DD['day']).dt.year
    out['book_by_year'] = DD.groupby('year').agg(n=('book_return','count'), mean_bp=('book_return', lambda s: s.mean()*1e4), coin_bp=('coin_return', lambda s: s.mean()*1e4))
    # positions: gain by forecast quintile when held
    H = D[(D.alloc < 0)].dropna(subset=['raw1'])
    H['g'] = H.alloc * H.raw1
    H['fq'] = pd.qcut(H.fc, 4, labels=False, duplicates='drop')
    out['held_by_fc_quart'] = H.groupby('fq').agg(n=('g','count'), fc=('fc','mean'), z=('z','mean'), gain_bp=('g', lambda s: s.mean()*1e4), n1_bp=('n1', lambda s: s.mean()*1e4))
    return out
