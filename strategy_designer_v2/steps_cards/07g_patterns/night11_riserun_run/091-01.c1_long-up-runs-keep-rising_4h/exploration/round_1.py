import numpy as np, pandas as pd

H = 18

def _prep(df):
    df = df.sort_values('timestamp').reset_index(drop=True).copy()
    c = df['close'].astype(float)
    df['r1'] = c.pct_change()
    df['up'] = (df['r1'] > 0).astype(int)
    # length of current up run ending at bar t
    run = np.zeros(len(df), dtype=int)
    u = df['up'].values
    for i in range(1, len(df)):
        run[i] = run[i-1] + 1 if u[i] == 1 else 0
    df['run_now'] = run
    df['prev_run'] = pd.Series(run).shift(1).fillna(0).astype(int).values
    df['trend60'] = c / c.shift(360) - 1
    df['fwd'] = c.shift(-H) / c - 1
    # gain of the run that just ended at t-1
    pr = df['prev_run'].values
    gain = np.full(len(df), np.nan)
    for i in range(len(df)):
        k = pr[i]
        if k >= 1 and i - 1 - k >= 0:
            gain[i] = c.iloc[i-1] / c.iloc[i-1-k] - 1
    df['run_gain'] = gain
    df['ret_k_any'] = np.nan
    df['vol30'] = df['r1'].rolling(180, min_periods=120).std()
    df['vol_ratio'] = df['vol30'] / df['r1'].rolling(720, min_periods=360).std()
    df['cell'] = np.arange(len(df)) // H
    df['day'] = pd.to_datetime(df['timestamp']).dt.floor('D')
    df['hour'] = pd.to_datetime(df['timestamp']).dt.hour
    df['wd'] = pd.to_datetime(df['timestamp']).dt.weekday
    return df

def _ct(dev, days):
    dev = np.asarray(dev, float); days = np.asarray(days)
    n = len(dev)
    if n < 3: return np.nan
    m = dev.mean()
    s = pd.Series(dev - m).groupby(days).sum().values
    se = np.sqrt((s**2).sum()) / n
    return m / se if se > 0 else np.nan

def explore(data):
    rows = []
    drift = {}
    usual = {}
    for coin, wins in data['bars'].items():
        g = []
        for w, df in wins.items():
            d = _prep(df)
            d['coin'] = coin; d['win'] = w
            rows.append(d)
            grid = d.iloc[::H]
            g.append(grid['fwd'].dropna())
        g = pd.concat(g)
        drift[coin] = g.mean(); usual[coin] = g.std()
    A = pd.concat(rows, ignore_index=True)
    A['drift'] = A['coin'].map(drift); A['usual'] = A['coin'].map(usual)
    A['unus'] = A['fwd'] - A['drift']
    A = A.dropna(subset=['fwd'])
    out = {}
    out['forecast_nonzero_share'] = float((A['forecast'] != 0).mean())
    out['regime_counts'] = A['regime'].value_counts()
    fall = A[A['trend60'] < -0.10]
    out['falling_bar_share'] = float((A['trend60'] < -0.10).mean())

    # cases: down bar ending up run, falling market, first per cell
    ev = fall[(fall['up'] == 0) & (fall['prev_run'] >= 1)]
    ev = ev.groupby(['coin', 'win', 'cell']).head(1)
    ev = ev.assign(lb=pd.cut(ev['prev_run'], [0, 1, 2, 3, 4, 6, 30]))
    tab = ev.groupby('lb', observed=True).apply(lambda x: pd.Series({
        'n': len(x), 'days': x['day'].nunique(), 'mean_unus_%': 100*x['unus'].mean(),
        'strength': (x['unus']/x['usual']).mean(), 't_day': _ct(x['unus'], x['day']),
        'mean_gain_%': 100*x['run_gain'].mean()}))
    out['falling_runend_by_len'] = tab
    out['falling_all_runends'] = pd.Series({'n': len(ev), 'days': ev['day'].nunique(),
        'mean_unus_%': 100*ev['unus'].mean(), 't_day': _ct(ev['unus'], ev['day']),
        'corr_len_unus': ev[['prev_run', 'unus']].corr().iloc[0, 1]})

    # baseline: falling-market grid bars, unusual move
    gb = fall.groupby(['coin', 'win', 'cell']).head(1)
    out['falling_grid_baseline'] = pd.Series({'n': len(gb), 'mean_unus_%': 100*gb['unus'].mean(),
        't_day': _ct(gb['unus'], gb['day'])})

    # all markets, run length, measured on the down bar
    ev2 = A[(A['up'] == 0) & (A['prev_run'] >= 1)].groupby(['coin', 'win', 'cell']).head(1)
    ev2 = ev2.assign(lb=pd.cut(ev2['prev_run'], [0, 1, 2, 3, 4, 6, 30]),
                     tr=pd.cut(ev2['trend60'], [-10, -0.1, 0.1, 10]))
    out['allmkt_runend_by_trend_len'] = ev2.groupby(['tr', 'lb'], observed=True).apply(lambda x: pd.Series({
        'n': len(x), 'mean_unus_%': 100*x['unus'].mean(), 't_day': _ct(x['unus'], x['day'])}))

    # long runs in falling mkt split by run gain (scaled by vol)
    lr = ev[ev['prev_run'] >= 3].copy()
    lr['gz'] = lr['run_gain'] / lr['vol30']
    lr['gq'] = pd.qcut(lr['gz'], 3, labels=['lo', 'mid', 'hi'])
    out['falling_run3plus_by_gain_tercile'] = lr.groupby('gq', observed=True).apply(lambda x: pd.Series({
        'n': len(x), 'mean_unus_%': 100*x['unus'].mean(), 't_day': _ct(x['unus'], x['day'])}))
    return out
