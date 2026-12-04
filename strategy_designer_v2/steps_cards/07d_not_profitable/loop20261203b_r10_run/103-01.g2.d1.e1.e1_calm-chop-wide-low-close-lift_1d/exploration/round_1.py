def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    out = {}
    raw = 'debug_info.components.wide_low_close.last_history_value'
    post = 'debug_info.components.wide_low_close.post_pipeline_value'
    rows = []
    daily = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b['ret1'] = b['close'].shift(-1) / b['close'] - 1
            b['ret2'] = b['close'].shift(-2) / b['close'] - 1
            b['ret5'] = b['close'].shift(-5) / b['close'] - 1
            rng = (b['high'] - b['low'])
            base = rng.shift(1).rolling(20).mean()
            b['mult'] = rng / base
            b['nearlow'] = (b['high'] - b['close']) / rng.replace(0, np.nan)
            b['rawc'] = (b['high'] - b['close']) / base
            b['dayret'] = b['close'] / b['close'].shift(1) - 1
            b['ret10past'] = b['close'] / b['close'].shift(10) - 1
            b['inreg'] = (b['regime_trend'] == 'choppy') & (b['regime_agitation'] == 'calm')
            b['pos'] = b['postRebalance_current_allocation']
            b['grossbar'] = b['pos'] * b['ret1']
            b['fee'] = (b['postRebalance_total_value'] - b['total_portfolio_value']) / b['total_portfolio_value']
            b['bookbar'] = b['postRebalance_total_value'].shift(-1) / b['postRebalance_total_value'] - 1
            b['pos_i'] = np.arange(len(b))
            b['coin'] = coin; b['win'] = w
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    R = B[B['inreg']].copy()
    out['regime bars, mean pos, share pos>0'] = pd.Series({'bars': len(R), 'mean_pos': R['pos'].mean(), 'share_pos': (R['pos'] > 0).mean(), 'mean_abs_alloc_change': R['allocation_change'].abs().mean() if 'allocation_change' in R else np.nan})
    # gross vs fee per regime bar
    out['per regime bar: gross gain, fee, book (bps)'] = pd.Series({'gross_bps': R['grossbar'].mean() * 1e4, 'fee_bps': R['fee'].mean() * 1e4, 'book_bps': R['bookbar'].mean() * 1e4, 'hold_bps': R['ret1'].mean() * 1e4})
    # grid 2-bar cases by quintile of raw component, and by mult and nearlow separately
    G = R[(R['pos_i'] % 2 == 0) & R['ret2'].notna() & R['rawc'].notna()].copy()
    G['q'] = pd.qcut(G['rawc'], 5, labels=False)
    out['ret2 by rawc quintile'] = G.groupby('q').agg(n=('ret2', 'size'), rawc=('rawc', 'mean'), ret2=('ret2', 'mean'), t=('ret2', lambda x: x.mean() / x.std() * np.sqrt(len(x))), pos=('pos', 'mean'))
    G['qm'] = pd.qcut(G['mult'], 3, labels=False)
    G['qn'] = pd.qcut(G['nearlow'], 3, labels=False)
    out['ret2 mean by mult tercile x nearlow tercile'] = G.pivot_table(index='qm', columns='qn', values='ret2', aggfunc='mean')
    out['n by mult x nearlow'] = G.pivot_table(index='qm', columns='qn', values='ret2', aggfunc='size')
    # 5-day on grid of 5
    G5 = R[(R['pos_i'] % 5 == 0) & R['ret5'].notna() & R['rawc'].notna()].copy()
    G5['q'] = pd.qcut(G5['rawc'], 5, labels=False)
    out['ret5 by rawc quintile (5-grid)'] = G5.groupby('q').agg(n=('ret5', 'size'), ret5=('ret5', 'mean'), t=('ret5', lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    # past 10d return context: ret2 by past10 tercile, all vs top rawc quintile
    G['p10'] = pd.qcut(G['ret10past'], 3, labels=False)
    out['ret2 by past10 tercile x rawc top quintile?'] = G.assign(top=G['q'] == 4).pivot_table(index='p10', columns='top', values='ret2', aggfunc=['mean', 'size'])
    # book daily on regime days, drawdowns
    R['grossd'] = R['grossbar']
    bd = R.groupby(['win', 'timestamp']).agg(book=('bookbar', 'mean'), hold=('ret1', 'mean'), pos=('pos', 'mean'), past10=('ret10past', 'mean'), rawc=('rawc', 'mean')).reset_index()
    bd['wn'] = bd['win'].str[1:].astype(int)
    bd = bd.sort_values(['wn', 'timestamp']).dropna(subset=['book'])
    eq = (1 + bd['book']).cumprod()
    dd = eq / eq.cummax() - 1
    bd['dd'] = dd.values
    out['max dd, days, yearly'] = pd.Series({'maxdd': dd.min(), 'days': len(bd), 'yearly': eq.iloc[-1] ** (365 / len(bd)) - 1})
    # deepest fall: find trough, the peak before
    ti = int(np.argmin(dd.values)); pi = int(np.argmax(eq.values[:ti + 1]))
    seg = bd.iloc[pi:ti + 1]
    out['deepest fall segment'] = pd.Series({'len_days': len(seg), 'book_sum': seg['book'].sum(), 'hold_sum': seg['hold'].sum(), 'mean_pos': seg['pos'].mean(), 'mean_past10': seg['past10'].mean(), 'windows': ','.join(sorted(seg['win'].unique()))})
    out['by window: book sum, hold sum, days, pos'] = bd.groupby('wn').agg(book=('book', 'sum'), hold=('hold', 'sum'), days=('book', 'size'), pos=('pos', 'mean'))
    # by coin
    out['by coin regime bars'] = R.groupby('coin').agg(n=('ret1', 'size'), hold_bps=('ret1', lambda x: x.mean() * 1e4), gross_bps=('grossbar', lambda x: x.mean() * 1e4), fee_bps=('fee', lambda x: x.mean() * 1e4), pos=('pos', 'mean'))
    # worst book days: past10 and dayret of the coin
    R['bad'] = R['grossbar'] < R['grossbar'].quantile(0.05)
    out['worst 5% bars context vs rest'] = R.groupby('bad').agg(pos=('pos', 'mean'), past10=('ret10past', 'mean'), dayret=('dayret', 'mean'), mult=('mult', 'mean'), nearlow=('nearlow', 'mean'))
    return out
