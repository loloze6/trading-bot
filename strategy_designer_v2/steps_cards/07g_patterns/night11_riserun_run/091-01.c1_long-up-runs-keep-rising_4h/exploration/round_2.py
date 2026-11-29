import numpy as np, pandas as pd
from scipy import stats

H = 18

def _prep(df):
    df = df.sort_values('timestamp').reset_index(drop=True).copy()
    c = df['close'].astype(float)
    df['r1'] = c.pct_change()
    df['up'] = (df['r1'] > 0).astype(int)
    run = np.zeros(len(df), dtype=int)
    u = df['up'].values
    for i in range(1, len(df)):
        run[i] = run[i-1] + 1 if u[i] == 1 else 0
    df['run_now'] = run
    df['prev_run'] = pd.Series(run).shift(1).fillna(0).astype(int).values
    df['trend60'] = c / c.shift(360) - 1
    df['fwd'] = c.shift(-H) / c - 1
    pr = df['prev_run'].values
    gain = np.full(len(df), np.nan)
    for i in range(len(df)):
        k = pr[i]
        if k >= 1 and i - 1 - k >= 0:
            gain[i] = c.iloc[i-1] / c.iloc[i-1-k] - 1
    df['run_gain'] = gain
    df['ret5d'] = c / c.shift(30) - 1
    df['vol30'] = df['r1'].rolling(180, min_periods=120).std()
    v = df['vol30']
    df['agit'] = v.rolling(2190, min_periods=360).apply(lambda x: (x <= x[-1]).mean(), raw=True)
    df['cell'] = np.arange(len(df)) // H
    df['day'] = pd.to_datetime(df['timestamp']).dt.floor('D')
    df['year'] = pd.to_datetime(df['timestamp']).dt.year
    return df

def _ct(dev, days):
    dev = np.asarray(dev, float); days = np.asarray(days)
    n = len(dev)
    if n < 3: return np.nan
    m = dev.mean()
    s = pd.Series(dev - m).groupby(days).sum().values
    se = np.sqrt((s**2).sum()) / n
    return m / se if se > 0 else np.nan

def _s(x):
    return pd.Series({'n': len(x), 'days': x['day'].nunique(),
                      'mean_unus_%': 100*x['unus'].mean(), 't_day': _ct(x['unus'], x['day'])})

def explore(data):
    rows = []; drift = {}; usual = {}
    for coin, wins in data['bars'].items():
        g = []
        for w, df in wins.items():
            d = _prep(df); d['coin'] = coin; d['win'] = w
            rows.append(d); g.append(d.iloc[::H]['fwd'].dropna())
        g = pd.concat(g); drift[coin] = g.mean(); usual[coin] = g.std()
    A = pd.concat(rows, ignore_index=True)
    A['drift'] = A['coin'].map(drift); A['usual'] = A['coin'].map(usual)
    A['unus'] = A['fwd'] - A['drift']
    A = A.dropna(subset=['fwd'])
    fall = A[A['trend60'] < -0.10].copy()
    # grid-based cells: first bar of each cell that is a run-end
    ev = fall[(fall['up'] == 0) & (fall['prev_run'] >= 1)].groupby(['coin','win','cell']).head(1).copy()
    sh = ev[ev['prev_run'] <= 2]
    lg = ev[ev['prev_run'] >= 4]
    gridb = fall.iloc[::1].groupby(['coin','win','cell']).head(1)
    out = {}
    out['short_vs_long_welch'] = pd.Series({'short_mean_%': 100*sh['unus'].mean(), 'long_mean_%': 100*lg['unus'].mean(),
        'welch_t_long_minus_short': stats.ttest_ind(lg['unus'], sh['unus'], equal_var=False).statistic,
        'short_minus_grid_welch_t': stats.ttest_ind(sh['unus'], gridb['unus'], equal_var=False).statistic})
    out['short_by_year'] = sh.groupby('year').apply(_s)
    out['short_by_coin'] = sh.groupby('coin').apply(_s)
    sh = sh.assign(ag=np.where(sh['agit'] > 0.5, 'agitated', 'calm'))
    out['short_by_agitation'] = sh.groupby('ag').apply(_s)
    # graded: within short runs, by depth of 60d fall and by 5-day return terciles
    sh = sh.assign(tq=pd.qcut(sh['trend60'], 3, labels=['deep','mid','shallow']),
                   r5q=pd.qcut(sh['ret5d'], 3, labels=['low','mid','high']),
                   gq=pd.qcut(sh['run_gain']/sh['vol30'], 3, labels=['lo','mid','hi']))
    out['short_by_trend_tercile'] = sh.groupby('tq', observed=True).apply(_s)
    out['short_by_5d_ret_tercile'] = sh.groupby('r5q', observed=True).apply(_s)
    out['short_by_scaled_gain_tercile'] = sh.groupby('gq', observed=True).apply(_s)
    # all falling grid bars by 5d return tercile (does the fall continue generally?)
    gb = gridb.assign(r5q=pd.qcut(gridb['ret5d'], 3, labels=['low','mid','high']),
                      ag=np.where(gridb['agit'] > 0.5, 'agitated', 'calm'))
    out['falling_grid_by_5d_tercile'] = gb.groupby('r5q', observed=True).apply(_s)
    out['falling_grid_by_agitation'] = gb.groupby('ag').apply(_s)
    # choppy agitated: run-ends short
    ch = A[(A['trend60'].abs() <= 0.10) & (A['agit'] > 0.5)]
    che = ch[(ch['up']==0)&(ch['prev_run']>=1)].groupby(['coin','win','cell']).head(1)
    che = che.assign(lb=pd.cut(che['prev_run'], [0,2,4,30]))
    out['choppy_agit_runend_by_len'] = che.groupby('lb', observed=True).apply(_s)
    return out
