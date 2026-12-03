import numpy as np, pandas as pd
from scipy import stats

def _pooled_t(df, col):
    g = df.groupby('day')[col].sum()
    n = len(df)
    if n < 5: return np.nan, n, len(g)
    m = df[col].mean()
    se = np.sqrt((g**2).sum()) / n
    return (m/se if se > 0 else np.nan), n, len(g)

def explore(data):
    rows = []
    for coin, wins in data["bars"].items():
        allr = []
        for w, b in wins.items():
            c = b['close'].astype(float).reset_index(drop=True)
            allr.append(c.pct_change().dropna())
        allr = pd.concat(allr)
        drift = allr.mean()
        for w, b in wins.items():
            b = b.reset_index(drop=True)
            c = b['close'].astype(float)
            r = c.pct_change()
            sd = r.rolling(30, min_periods=30).std()
            sd10 = r.rolling(10, min_periods=10).std()
            z = r / sd
            tr60 = (c / c.shift(60) - 1) * 100
            volmed = sd.expanding(min_periods=30).median()
            ts = pd.to_datetime(b['timestamp'])
            d = pd.DataFrame({
                'coin': coin, 'win': w, 'pos': np.arange(len(b)),
                'day': ts.dt.floor('D'), 'year': ts.dt.year,
                'z': z, 'tr60': tr60, 'agit': (sd > volmed).astype(float),
                'agit_glob': (sd > allr.std()).astype(float),
                'vr': sd / volmed,
                'n1': c.shift(-1)/c - 1 - drift,
                'n2': c.shift(-2)/c - 1 - 2*drift,
                'n2b': c.shift(-2)/c.shift(-1) - 1 - drift,
                'raw1': c.shift(-1)/c - 1,
                'sd': sd,
            })
            d.loc[tr60.isna() | sd.isna(), 'agit'] = np.nan
            rows.append(d)
    D = pd.concat(rows, ignore_index=True)
    D = D[D.tr60 < -10]
    out = {}
    FA = D[(D.agit == 1) & (D.z > 0)].dropna(subset=['n1'])
    FC = D[(D.agit == 0) & (D.z > 0)].dropna(subset=['n1'])
    res = []
    for name, g in [('agit up all', FA), ('agit z0-1', FA[FA.z <= 1]), ('agit z>1', FA[FA.z > 1]),
                    ('calm up all', FC), ('calm z0-1', FC[FC.z <= 1]),
                    ('agitglob up z0-1', D[(D.agit_glob == 1) & (D.z > 0) & (D.z <= 1)].dropna(subset=['n1'])),
                    ('agitglob=0 up z0-1', D[(D.agit_glob == 0) & (D.z > 0) & (D.z <= 1)].dropna(subset=['n1']))]:
        t, n, nd = _pooled_t(g, 'n1')
        res.append((name, n, nd, g.n1.mean()*100, (g.n1/g.sd).mean(), t))
    out['cells_n1'] = pd.DataFrame(res, columns=['cell','n','days','mean%','strength','tpool'])
    # grading inside agitated up days: z quartiles
    FA2 = FA.copy(); FA2['q'] = pd.qcut(FA2.z, 5, labels=False)
    res = []
    for k, g in FA2.groupby('q'):
        t, n, nd = _pooled_t(g, 'n1'); res.append((k, n, g.z.mean(), g.n1.mean()*100, t))
    out['agit_up_by_z_quint'] = pd.DataFrame(res, columns=['q','n','z','mean%','tpool'])
    # grading by vol ratio (agitation strength) on small up days
    S = D[(D.z > 0) & (D.z <= 1)].dropna(subset=['n1','vr']).copy()
    S['vq'] = pd.qcut(S.vr, 5, labels=False)
    res = []
    for k, g in S.groupby('vq'):
        t, n, nd = _pooled_t(g, 'n1'); res.append((k, n, g.vr.mean(), g.n1.mean()*100, t))
    out['smallup_by_volratio_quint'] = pd.DataFrame(res, columns=['q','n','vr','mean%','tpool'])
    # day 2 after (separately), and 2-day grid
    g = FA[FA.z <= 1].dropna(subset=['n2b'])
    t, n, nd = _pooled_t(g, 'n2b')
    G2 = FA[(FA.z <= 1) & (FA.pos % 2 == 0)].dropna(subset=['n2'])
    t2, n2, nd2 = _pooled_t(G2, 'n2')
    out['agit_small_later'] = pd.DataFrame([('day2 only', n, g.n2b.mean()*100, t), ('2d grid', n2, G2.n2.mean()*100, t2)],
                                          columns=['what','n','mean%','tpool'])
    # robustness: by year and coin
    A = FA[FA.z <= 1]
    res = []
    for y, g in A.groupby('year'):
        t, n, nd = _pooled_t(g, 'n1'); res.append((y, n, g.n1.mean()*100, t))
    out['agit_small_by_year'] = pd.DataFrame(res, columns=['year','n','mean%','tpool'])
    res = []
    for cn, g in A.groupby('coin'):
        t, n, nd = _pooled_t(g, 'n1'); res.append((cn, n, g.n1.mean()*100, t))
    out['agit_small_by_coin'] = pd.DataFrame(res, columns=['coin','n','mean%','tpool'])
    # down days in falling agitated (rebound, already held) for contrast
    DA = D[(D.agit == 1) & (D.z < 0)].dropna(subset=['n1'])
    t, n, nd = _pooled_t(DA, 'n1')
    out['agit_down_n1'] = pd.DataFrame([(n, nd, DA.n1.mean()*100, t)], columns=['n','days','mean%','tpool'])
    # within agitated up days, continuous: corr of z with n1
    out['agit_up_spearman_z_n1'] = float(stats.spearmanr(FA.z, FA.n1).correlation)
    out['agit_up_spearman_vr_n1'] = float(stats.spearmanr(FA.vr, FA.n1, nan_policy='omit').correlation)
    return out
