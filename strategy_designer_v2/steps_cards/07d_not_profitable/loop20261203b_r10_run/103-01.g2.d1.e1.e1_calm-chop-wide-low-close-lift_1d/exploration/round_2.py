def explore(data):
    import numpy as np, pandas as pd
    out = {}
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.copy().reset_index(drop=True)
            b['ret1'] = b['close'].shift(-1) / b['close'] - 1
            b['ret2'] = b['close'].shift(-2) / b['close'] - 1
            b['ret4'] = b['close'].shift(-4) / b['close'] - 1
            rng = (b['high'] - b['low'])
            base = rng.shift(1).rolling(20).mean()
            b['rawc'] = (b['high'] - b['close']) / base
            b['rawpct'] = b['rawc'].rolling(60, min_periods=20).apply(lambda x: (x[:-1] < x[-1]).mean(), raw=True)
            b['past10'] = b['close'] / b['close'].shift(10) - 1
            b['past20'] = b['close'] / b['close'].shift(20) - 1
            b['inreg'] = (b['regime_trend'] == 'choppy') & (b['regime_agitation'] == 'calm')
            b['pos'] = b['postRebalance_current_allocation']
            b['bookbar'] = b['postRebalance_total_value'].shift(-1) / b['postRebalance_total_value'] - 1
            b['pos_i'] = np.arange(len(b)); b['coin'] = coin; b['win'] = w
            b['wn'] = int(w[1:])
            # simulated variants: unit position held 2 bars on grid signals, cost 0.32% per round trip
            rows.append(b)
    B = pd.concat(rows, ignore_index=True)
    R = B[B['inreg']].copy()
    G = R[(R['pos_i'] % 2 == 0) & R['ret2'].notna() & R['rawpct'].notna()].copy()
    G['pq'] = pd.cut(G['rawpct'], [-0.01, 0.5, 0.8, 1.01], labels=['low', 'mid', 'top'])
    G['neg10'] = G['past10'] < 0
    out['ret2 by rank-in-60 group'] = G.groupby('pq').agg(n=('ret2', 'size'), ret2=('ret2', 'mean'), t=('ret2', lambda x: x.mean() / x.std() * np.sqrt(len(x))), pos=('pos', 'mean'))
    out['ret2 by rank group x past10<0'] = G.pivot_table(index='pq', columns='neg10', values='ret2', aggfunc=['mean', 'size'])
    out['ret2 by rank group x window half'] = G.assign(late=G['wn'] >= 12).pivot_table(index='pq', columns='late', values='ret2', aggfunc=['mean', 'size'])
    G4 = R[(R['pos_i'] % 4 == 0) & R['ret4'].notna() & R['rawpct'].notna()].copy()
    G4['pq'] = pd.cut(G4['rawpct'], [-0.01, 0.5, 0.8, 1.01], labels=['low', 'mid', 'top'])
    out['ret4 by rank group (4-grid)'] = G4.groupby('pq').agg(n=('ret4', 'size'), ret4=('ret4', 'mean'), t=('ret4', lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    # simulated books on regime days: position weights
    def sim(wfun, name):
        R2 = R.copy()
        R2['w'] = wfun(R2).fillna(0).clip(lower=0)
        # hold each signal 2 bars: position = max of today and yesterday signal
        R2['w'] = R2.groupby(['coin', 'win'])['w'].transform(lambda s: np.maximum(s, s.shift(1).fillna(0)))
        R2['chg'] = R2.groupby(['coin', 'win'])['w'].diff().abs().fillna(R2['w'])
        R2['g'] = R2['w'] * R2['ret1'] - R2['chg'] * 0.0016
        d = R2.dropna(subset=['ret1']).groupby(['wn', 'timestamp'])['g'].mean().sort_index()
        eq = (1 + d).cumprod(); dd = (eq / eq.cummax() - 1).min()
        yr = eq.iloc[-1] ** (365 / len(d)) - 1
        return pd.Series({'mean_bps': d.mean() * 1e4, 'sharpe': d.mean() / d.std() * np.sqrt(365), 'yearly': yr, 'maxdd': dd, 'calmar': yr / -dd if dd < 0 else np.nan, 'exposure': R2['w'].mean()})
    res = {}
    res['actual-like (pos)'] = sim(lambda r: r['pos'], 'a')
    res['unit always'] = sim(lambda r: pd.Series(1.0, index=r.index), 'b')
    res['graded rank above half'] = sim(lambda r: (r['rawpct'] - 0.5) * 2, 'c')
    res['graded rank above half & past10<0'] = sim(lambda r: (r['rawpct'] - 0.5) * 2 * (r['past10'] < 0), 'd')
    res['graded rank>half & past20<0'] = sim(lambda r: (r['rawpct'] - 0.5) * 2 * (r['past20'] < 0), 'e')
    out['simulated books'] = pd.DataFrame(res).T
    # condition alone: past10<0 without top signal
    out['ret2 past10<0 with/without rank>0.5'] = G.assign(sig=G['rawpct'] > 0.5).pivot_table(index='neg10', columns='sig', values='ret2', aggfunc=['mean', 'size'])
    # deepest fall in w18: by coin
    W = R[R['wn'] == 18]
    out['w18 by coin'] = W.groupby('coin').agg(n=('ret1', 'size'), hold=('ret1', 'sum'), pos=('pos', 'mean'), rawpct=('rawpct', 'mean'))
    return out
