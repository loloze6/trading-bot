def explore(data):
    import numpy as np, pandas as pd
    from scipy import stats
    rows = []
    for coin, ws in data['bars'].items():
        for w, b in ws.items():
            b = b.copy().reset_index(drop=True)
            b['day'] = pd.to_datetime(b['timestamp'], utc=True).dt.floor('D')
            c = b['close']
            b['r1'] = c.shift(-1) / c - 1
            for h in [1, 2, 3, 5, 10]:
                b['f%d' % h] = c.shift(-h) / c - 1
            b['up'] = c / c.shift(1) - 1
            v = b['volume']
            b['vx'] = v / v.shift(1).rolling(30, min_periods=20).mean() - 1
            b['rc'] = (b['regime_trend'] == 'rising') & (b['regime_agitation'] == 'calm')
            b['pos'] = b['postRebalance_current_allocation'].fillna(0)
            d = data['days'][coin][w].copy()
            d['day'] = pd.to_datetime(d['day'], utc=True).dt.floor('D')
            br = d.drop_duplicates('day').set_index('day')['book_return']
            b['bnext'] = b['day'].map(br).shift(-1)
            b['coin'] = coin; b['win'] = w; b['i'] = np.arange(len(b))
            b['year'] = b['day'].dt.year
            rows.append(b[['day', 'coin', 'win', 'year', 'i', 'r1', 'f1', 'f2', 'f3', 'f5', 'f10', 'up', 'vx', 'rc', 'pos', 'bnext', 'forecast']])
    A = pd.concat(rows, ignore_index=True)
    out = {}
    cm = A.groupby('coin')['r1'].mean()
    R = A[A.rc & A.bnext.notna() & A.r1.notna()].copy()
    R['n'] = R.groupby('day')['coin'].transform('count')
    R['contrib'] = R['bnext'] / R['n']
    R['mkt'] = R['pos'] * R['coin'].map(cm) / R['n']
    R['hold'] = R['r1'] / R['n']
    bd = R.groupby('day')[['contrib', 'mkt', 'hold']].sum()
    out['book_days'] = pd.Series({'days': len(bd), 'book_mean_bps': bd.contrib.mean() * 1e4,
                                  'market_part_bps': bd.mkt.mean() * 1e4, 'hold_mean_bps': bd.hold.mean() * 1e4,
                                  'book_sharpe': bd.contrib.mean() / bd.contrib.std() * np.sqrt(365),
                                  'hold_sharpe': bd.hold.mean() / bd.hold.std() * np.sqrt(365),
                                  'share_top10_days': bd.contrib.nlargest(10).sum() / bd.contrib.sum(),
                                  'share_top5pct_days': bd.contrib.nlargest(max(1, len(bd) // 20)).sum() / bd.contrib.sum()})
    tot = R.contrib.sum()
    out['by_coin'] = R.groupby('coin').agg(days=('contrib', 'size'), share=('contrib', lambda x: x.sum() / tot),
                                           posmean=('pos', 'mean'), holdsum=('hold', 'sum'))
    out['by_window'] = R.groupby('win').agg(days=('contrib', 'size'), share=('contrib', lambda x: x.sum() / tot),
                                            holdshare=('hold', lambda x: x.sum() / R.hold.sum()))
    # position after up vs down days
    R['kind'] = np.where(R.up > 0, np.where(R.vx > 0, 'up_heavy', 'up_light'), 'down')
    out['book_by_daykind'] = R.groupby('kind').agg(n=('contrib', 'size'), pos=('pos', 'mean'),
                                                   share=('contrib', lambda x: x.sum() / tot),
                                                   coin_next_bps=('r1', lambda x: x.mean() * 1e4))
    # signal analysis by horizon
    res = []
    for h in [1, 2, 3, 5, 10]:
        f = 'f%d' % h
        G = A[(A.i % h == 0) & A[f].notna()].copy()
        drift = G.groupby('coin')[f].mean()
        G['ex'] = G[f] - G.coin.map(drift)
        G = G[G.rc & G.up.notna() & G.vx.notna()]
        G['kind'] = np.where(G.up > 0, np.where(G.vx > 0, 'up_heavy', 'up_light'), 'down')
        for k, g in list(G.groupby('kind')) + [('all_rc', G)]:
            dd = g.groupby('day')['ex'].sum()
            t = g.ex.mean() / (dd.std() * np.sqrt(len(dd)) / len(g)) if len(dd) > 2 else np.nan
            res.append({'h': h, 'kind': k, 'n': len(g), 'days': len(dd), 'ex_mean_pct': g.ex.mean() * 100,
                        'tot_mean_pct': g[f].mean() * 100, 't': t})
    out['horizon_kind'] = pd.DataFrame(res)
    # 3-day cases graded
    G = A[(A.i % 3 == 0) & A.f3.notna()].copy()
    G['ex'] = G.f3 - G.coin.map(G.groupby('coin')['f3'].mean())
    C = G[G.rc & (G.up > 0) & G.vx.notna()].copy()
    C['vq'] = pd.qcut(C.vx, 5, labels=False)
    C['uq'] = pd.qcut(C.up, 5, labels=False)
    out['vx_quintile'] = C.groupby('vq').agg(n=('ex', 'size'), vx=('vx', 'mean'), ex=('ex', lambda x: x.mean() * 100),
                                            t=('ex', lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    out['upsize_quintile'] = C.groupby('uq').agg(n=('ex', 'size'), up=('up', 'mean'), ex=('ex', lambda x: x.mean() * 100),
                                                t=('ex', lambda x: x.mean() / x.std() * np.sqrt(len(x))))
    out['cases_by_coin'] = C[C.vx > 0].groupby('coin').agg(n=('ex', 'size'), ex=('ex', lambda x: x.mean() * 100))
    return out
