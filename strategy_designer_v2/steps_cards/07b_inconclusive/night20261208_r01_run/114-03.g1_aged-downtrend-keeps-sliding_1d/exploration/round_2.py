def explore(data):
    import pandas as pd, numpy as np
    rows = []
    for coin, wins in data['bars'].items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df['close'].values
            n = len(df)
            fall = (df['regime_trend'] == 'falling').values
            # days since falling state began (within window; first-bar runs flagged)
            age = np.full(n, np.nan); run = 0; censored = np.zeros(n, bool); cen = False
            for i in range(n):
                if fall[i]:
                    if run == 0:
                        cen = (i == 0)
                    run += 1; age[i] = run; censored[i] = cen
                else:
                    run = 0
            # prior 10-day return (rebound measure)
            prior = np.full(n, np.nan)
            prior[10:] = c[10:] / c[:-10] - 1
            for h in (5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, r=c[i+h]/c[i]-1,
                                     ts=df['timestamp'].iloc[i], fall=fall[i],
                                     ag=df['regime_agitation'].iloc[i], age=age[i],
                                     cen=censored[i], prior=prior[i]))
    R = pd.DataFrame(rows)
    R['hold'] = R.groupby(['coin', 'h'])['r'].transform('mean')
    R['ex'] = R['r'] - R['hold']
    R['day'] = pd.to_datetime(R['ts']).dt.floor('D')
    F = R[R.fall].copy()

    def tmean(x, d):
        x = np.asarray(x, float); m = x.mean()
        g = pd.Series(x - m).groupby(np.asarray(d)).sum()
        se = np.sqrt((g**2).sum()) / len(x)
        return m / se if se > 0 else np.nan

    def slope(x, y, d):
        x = np.asarray(x, float); y = np.asarray(y, float)
        xc = x - x.mean(); sxx = (xc**2).sum()
        b = (xc*y).sum()/sxx; a = y.mean() - b*x.mean()
        e = y - a - b*x
        g = pd.Series(xc*e).groupby(np.asarray(d)).sum()
        se = np.sqrt((g**2).sum())/sxx
        return b, b/se
    out = {}
    sl = []
    for h in (5, 10, 20):
        for ag in ['all', 'calm', 'agitated']:
            s = F[F.h == h] if ag == 'all' else F[(F.h == h) & (F.ag == ag)]
            s = s.dropna(subset=['age'])
            if len(s) > 5:
                b, t = slope(s.age, s.ex, s.day)
                sl.append(dict(h=h, ag=ag, n=len(s), days=s.day.nunique(), slope_per_100d=b*100, t=t,
                               mean_ex=s.ex.mean(), t_mean=tmean(s.ex, s.day), mean_total=s.r.mean()))
    out['slope ex on state age (days since falling began)'] = pd.DataFrame(sl)
    # brief's rebound claim: prior 10d return vs next 10d, young vs old
    s = F[(F.h == 10)].dropna(subset=['age', 'prior']).copy()
    s['grp'] = np.where(s.age <= 40, 'young<=40', 'old>40')
    rb = []
    for g in ['young<=40', 'old>40']:
        q = s[s.grp == g]
        b, t = slope(q.prior, q.ex, q.day)
        rb.append(dict(grp=g, n=len(q), slope_next_on_prior=b, t=t))
    out['rebound giveback h10'] = pd.DataFrame(rb)
    # calm only, by age tercile, h10
    q = F[(F.h == 10) & (F.ag == 'calm')].dropna(subset=['age']).copy()
    q['tq'] = pd.qcut(q.age.rank(method='first'), 3, labels=['young', 'mid', 'old'])
    out['calm h10 by age tercile'] = q.groupby('tq').apply(lambda g: pd.Series(dict(n=len(g), age_med=g.age.median(), mean_ex=g.ex.mean(), t=tmean(g.ex, g.day), share_neg=(g.ex<0).mean())))
    # per-window sign of calm old excess
    q2 = F[(F.h == 10) & (F.ag == 'calm')]
    out['calm h10 per window'] = q2.groupby('w').apply(lambda g: pd.Series(dict(n=len(g), mean_ex=g.ex.mean())))
    out['counts falling grid h10 by agitation'] = F[F.h == 10].groupby('ag').size()
    return out
