def explore(data):
    import numpy as np, pandas as pd
    rows = []
    for coin, wins in data["bars"].items():
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            lo = b['low'].values.astype(float); hi = b['high'].values.astype(float)
            c = b['close'].values.astype(float); n = len(b)
            swl = np.zeros(n, bool); swh = np.zeros(n, bool)
            for i in range(2, n-2):
                if lo[i] <= lo[i-2:i+3].min(): swl[i] = True
                if hi[i] >= hi[i-2:i+3].max(): swh[i] = True
            r1 = np.r_[np.nan, c[1:]/c[:-1]-1]
            vol20 = pd.Series(r1).rolling(20).std().values
            tr = b['regime_trend'].values; ag = b['regime_agitation'].values
            for t in range(n):
                d = {'coin': coin, 'w': w, 't': t, 'cell': t//5, 'grid': t % 5 == 0,
                     'trend': tr[t], 'agit': ag[t], 'vol20': vol20[t],
                     'ret5': c[t]/c[t-5]-1 if t >= 5 else np.nan,
                     'fwd5': c[t+5]/c[t]-1 if t+5 < n else np.nan,
                     'fwd1': c[t+1]/c[t]-1 if t+1 < n else np.nan,
                     'wd': pd.Timestamp(b['timestamp'].iloc[t]).weekday()}
                if t >= 92:
                    js = np.arange(t-90, t-1)
                    L = lo[js][swl[js]]; H = hi[js][swh[js]]
                    d['tl'] = int((np.abs(L/c[t]-1) <= 0.02).sum()) if len(L) else 0
                    d['th'] = int((np.abs(H/c[t]-1) <= 0.02).sum()) if len(H) else 0
                    if len(L):
                        m = L.min(); d['brkL'] = (c[t] < m) and (c[t-1] >= m)
                        d['tlm'] = int((np.abs(L/m-1) <= 0.02).sum())
                    if len(H):
                        M = H.max(); d['brkH'] = (c[t] > M) and (c[t-1] <= M)
                        d['thm'] = int((np.abs(H/M-1) <= 0.02).sum())
                rows.append(d)
    df = pd.DataFrame(rows)
    g = df[df.grid]
    drift = g.groupby('coin')['fwd5'].mean(); drift1 = df.groupby('coin')['fwd1'].mean()
    df['x5'] = df['fwd5'] - df['coin'].map(drift)
    df['x1'] = df['fwd1'] - df['coin'].map(drift1)
    def st(s):
        s = s.dropna(); n = len(s)
        return pd.Series({'mean%': 100*s.mean() if n else np.nan,
                          't': s.mean()/(s.std()/np.sqrt(n)) if n > 2 else np.nan, 'n': n})
    def first(sub):
        return sub.sort_values('t').groupby(['coin', 'w', 'cell']).head(1)
    def bucket(x):
        return pd.cut(x, [-1, 0, 1, 2, 3, 100], labels=['0', '1', '2', '3', '4+'])
    out = {}
    near = df[(df.tl >= 1) & (df.ret5 < 0)].copy(); near = first(near)
    near['b'] = bucket(near.tl)
    out['near low after fall: x5 by trend,touches'] = near.groupby(['trend', 'b'], observed=True)['x5'].apply(st).unstack()
    bl = first(df[df.brkL == True].copy()); bl['b'] = bucket(bl.tlm)
    out['break below 90d swing low: x5 by trend,touches'] = bl.groupby(['trend', 'b'], observed=True)['x5'].apply(st).unstack()
    bh = first(df[df.brkH == True].copy()); bh['b'] = bucket(bh.thm)
    out['break above 90d swing high: x5 by trend,touches'] = bh.groupby(['trend', 'b'], observed=True)['x5'].apply(st).unstack()
    nh = first(df[(df.th >= 1) & (df.ret5 > 0)].copy()); nh['b'] = bucket(nh.th)
    out['near high after rise: x5 by trend,touches'] = nh.groupby(['trend', 'b'], observed=True)['x5'].apply(st).unstack()
    g = df[df.grid & df.ret5.notna() & df.vol20.notna()].copy()
    g['z'] = g.ret5/(g.vol20*np.sqrt(5))
    g['q'] = pd.qcut(g.z, 5, labels=['q1low', 'q2', 'q3', 'q4', 'q5high'])
    g['reg'] = g.trend + '_' + g.agit
    out['grid x5 by regime and 5d-return quintile'] = g.groupby(['reg', 'q'], observed=True)['x5'].apply(lambda s: 100*s.mean()).unstack()
    out['grid x5 counts'] = g.groupby(['reg', 'q'], observed=True)['x5'].count().unstack()
    f = df[df.trend == 'falling']
    out['falling: next-day excess by weekday'] = f.groupby('wd')['x1'].apply(st).unstack()
    tr = pd.concat([t for wins in data['trades'].values() for t in wins.values()], ignore_index=True)
    tr['fq'] = pd.qcut(tr.entry_forecast.abs().rank(method='first'), 3, labels=['small', 'mid', 'large'])
    out['trades net pnl by |entry forecast| tercile'] = tr.groupby('fq', observed=True)['net_profit_loss_percent'].apply(lambda s: st(s/100)).unstack()
    return out
