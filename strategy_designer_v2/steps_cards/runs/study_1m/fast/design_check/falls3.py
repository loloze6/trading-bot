"""Own rebuild of A23 (falls shared by nearly all coins come back) and its crossing with A21 (bitcoin's lead). Kraken joined hourly closes, 24 live coins, entry one hour after the sign."""
import pandas as pd, numpy as np, json
from pathlib import Path
R=Path("/home/user/trading-bot"); C=json.load(open(R/"trading-bot/portfolios/v8_24coins/portfolio.json"))["coins"]
P=pd.concat({c:pd.read_csv(R/f"trading-bot/local_data/joined/kraken_{c}_1h.csv",usecols=[0,4],index_col=0,parse_dates=True).iloc[:,0] for c in C},axis=1)[:"2026-08-31"].ffill(limit=6)
r=P.pct_change(fill_method=None); a=r.abs(); X=a.rolling(24).mean()/a.rolling(720,min_periods=600).mean()
# agitated: above the 80th percentile of all coins' ratios in the 12 months before this month
q={}
for m in pd.period_range("2018-01","2026-08",freq="M"):
    z=X[m.start_time-pd.DateOffset(years=1):m.start_time-pd.Timedelta(hours=1)].iloc[::6].values.ravel(); z=z[~np.isnan(z)]
    q[m]=np.quantile(z,.8) if len(z)>2000 else np.nan
Q=pd.Series(X.index.to_period("M").map(q),index=X.index).astype(float)
hot=X.gt(Q,axis=0); d24=P/P.shift(24)-1; nx=P.shift(-25)/P.shift(-1)-1; n5=P.shift(-121)/P.shift(-1)-1
alive=P.notna()&Q.notna().values[:,None]; n=alive.sum(axis=1)
fall=(hot&(d24<0)).sum(axis=1)/n; rise=(hot&(d24>0)).sum(axis=1)/n; M=nx.mean(axis=1); M5=n5.mean(axis=1)
"""One entry a moment (first hour the sign is on, next one at least 72 h later), entry 1 h after, held H hours. Splits written before reading: 30-day market up/down; bitcoin ahead/behind over 30 days; size of the fall; the first fall in 10 days or a repeated one."""
import warnings; warnings.filterwarnings("ignore")
base=P["2022":].mean(axis=1)
fwd={H:(P.shift(-1-H)/P.shift(-1)-1).mean(axis=1) for H in (4,12,24,48,72)}
def firsts(s,gap=72):
    k=[]
    for u in s.index[s.values]:
        if not k or u-k[-1]>pd.Timedelta(hours=gap): k.append(u)
    return pd.DatetimeIndex(k)
def st(x):
    x=x.dropna(); return f"n {len(x):3d}  {100*x.mean():+.2f} % (error {100*x.std()/max(len(x),1)**.5:.2f}), {100*(x>0).mean():.0f} % up"
k=firsts(fall>.67)
"""Test of B26 written before reading: cut = the middle value of the moments BEFORE (at least 10). Readings: agitation of the last 24 h (the study's); the same, of the 24 h / 72 h / 7 days that ended BEFORE the fall's 24 h began (is it 'already shaken'?)."""
y=fwd[24].reindex(k); h=a.mean(axis=1); base30=h.rolling(720).mean()
Z={"last 24 h, the fall included (study)":X.mean(axis=1),"24 h before the fall began":(h.rolling(24).mean()/base30).shift(24),"3 days before the fall began":(h.rolling(72).mean()/base30).shift(24),"7 days before the fall began":(h.rolling(168).mean()/base30).shift(24)}
def ev(z,nm):
    z=z.reindex(k); past=pd.Series([z.iloc[:i].median() if i>=10 else np.nan for i in range(len(z))],index=k); ok=past.notna()&y.notna(); up=z>past
    for era,e in (("2018-21",k<"2022"),("2022-26",k>="2022")):
        A,B=y[ok&e&up],y[ok&e&~up]; d=A.mean()-B.mean(); s=(A.var()/len(A)+B.var()/len(B))**.5
        print(f" {nm:38s} {era} MORE {st(A)}, worst {100*A.min():.0f} | LESS {st(B)}, worst {100*B.min():.0f} | difference {100*d:+.2f} ({d/s:+.1f} errors), rank link {z[ok&e].corr(y[ok&e],method='spearman'):+.2f}")
    return ok&up
U={n_:ev(z,n_) for n_,z in Z.items()}
m=U["last 24 h, the fall included (study)"]; print(" by year, study's cut, more | less:")
for Y in range(2018,2027):
    i=k.year==Y; print(f"  {Y}: {st(y[i&m])} | {st(y[i&~m])}")
rng=np.random.default_rng(1); print(" 27 readings tried: best |difference| in errors that luck gives, 95 of 100:",end=" ")
e=k>="2022"; v=y[e].dropna().values; L=[]
for _ in range(1000):
    b=0
    for _ in range(27):
        g=rng.random(len(v))<39/109; A,B=v[g],v[~g]; b=max(b,abs(A.mean()-B.mean())/(A.var(ddof=1)/len(A)+B.var(ddof=1)/len(B))**.5)
    L.append(b)
print(round(np.quantile(L,.95),1))
