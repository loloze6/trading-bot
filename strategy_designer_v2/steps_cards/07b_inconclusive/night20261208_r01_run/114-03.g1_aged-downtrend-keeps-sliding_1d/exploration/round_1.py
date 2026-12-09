def explore(data):
    import pandas as pd, numpy as np
    rows = []
    agecol = 'debug_info.components.fall_age.last_history_value'
    for coin, wins in data['bars'].items():
        for w, df in wins.items():
            df = df.reset_index(drop=True)
            c = df['close'].values
            n = len(df)
            age = df[agecol].values if agecol in df.columns else np.full(n, np.nan)
            for h in (5, 10, 20):
                for i in range(0, n - h, h):
                    rows.append(dict(coin=coin, w=w, h=h, r=c[i+h]/c[i]-1,
                                     ts=df['timestamp'].iloc[i],
                                     trend=df['regime_trend'].iloc[i],
                                     ag=df['regime_agitation'].iloc[i],
                                     age=age[i]))
    R = pd.DataFrame(rows)
    R['hold'] = R.groupby(['coin', 'h'])['r'].transform('mean')
    R['ex'] = R['r'] - R['hold']
    R['day'] = pd.to_datetime(R['ts']).dt.floor('D')
    F = R[(R.trend == 'falling')].copy()
    F['age'] = F['age'].abs()
    F = F.dropna(subset=['age'])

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

    bins = [0, 40, 60, 100, 180, 400]
    labels = ['20-40', '40-60', '60-100', '100-180', '180+']
    F['ageb'] = pd.cut(F['age'], bins, labels=labels)
    out = {}
    tab = []
    for h in (5, 10, 20):
        for b in labels:
            s = F[(F.h == h) & (F.ageb == b)]
            if len(s) > 2:
                tab.append(dict(h=h, age=b, n=len(s), days=s.day.nunique(),
                                mean_ex=s.ex.mean(), t=tmean(s.ex, s.day),
                                mean_total=s.r.mean()))
    out['by age bin and horizon'] = pd.DataFrame(tab)
    sl = []
    for h in (5, 10, 20):
        s = F[F.h == h]
        b, t = slope(s.age, s.ex, s.day)
        sl.append(dict(h=h, n=len(s), slope_per_100d=b*100, t=t))
    out['slope ex on age'] = pd.DataFrame(sl)
    F['young'] = np.where(F.age <= 60, 'young<=60', 'old>60')
    t2 = []
    for h in (10, 20):
        for ag in ['calm', 'agitated', 'unknown']:
            for y in ['young<=60', 'old>60']:
                s = F[(F.h == h) & (F.ag == ag) & (F.young == y)]
                if len(s) > 2:
                    t2.append(dict(h=h, ag=ag, grp=y, n=len(s), mean_ex=s.ex.mean(), t=tmean(s.ex, s.day)))
    out['agitation x young/old'] = pd.DataFrame(t2)
    t3 = []
    for coin in F.coin.unique():
        for y in ['young<=60', 'old>60']:
            s = F[(F.h == 10) & (F.coin == coin) & (F.young == y)]
            if len(s) > 2:
                t3.append(dict(coin=coin, grp=y, n=len(s), mean_ex=s.ex.mean()))
    out['coin x young/old h10'] = pd.DataFrame(t3)
    s = F[F.h == 10]
    out['by window h10'] = s.groupby('w').apply(lambda g: pd.Series(dict(n=len(g), young_ex=g[g.young=='young<=60'].ex.mean(), old_ex=g[g.young=='old>60'].ex.mean()))).reset_index()
    out['hold mean 10d per coin'] = R[R.h == 10].groupby('coin')['r'].mean()
    return out
