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
btc=[c for c in C if c.startswith("BTC") or c.startswith("XBT")]; print("bitcoin in list:",btc,len(C),"coins")
def line(k,s,H=72):
    s=s.dropna()
    if len(s)<5: return f"{k}: {len(s)} hours"
    g=s.groupby((s.index-pd.Timestamp("2018-01-01")).total_seconds()//(3600*H)); A,b=g.sum(),g.size(); mu=s.mean(); e=np.sqrt(((A-mu*b)**2).sum())/len(s)
    return f"{k}: {1e4*mu:+6.0f} bps (error {1e4*e:.0f}), up {100*(s>0).mean():.0f} % | {len(s)} hours in {len(b)} separate moments; by moment {1e4*(A/b).mean():+.0f}, {int((A/b>0).sum())} of {len(b)} up"
for era,(x,y) in {"2018-21":("2018","2021"),"2022-26":("2022","2026")}.items():
    print("\n",era,"| next 24 h of the average coin, entry 1 h later"); S=slice(x,y); print(line("  every hour",M[S]))
    for lo,hi in ((0,.1),(.1,.33),(.33,.67),(.67,1.01)): print(line(f"  FALL shared by {lo:.0%}-{min(hi,1):.0%}",M[S][(fall[S]>lo)&(fall[S]<=hi)]))
    print(line("  RISE shared by 67%+",M[S][rise[S]>.67])); print(line("  RISE shared 67%+, next 5 d",M5[S][rise[S]>.67],H=240)); print(line("  FALL shared 67%+, next 5 d",M5[S][fall[S]>.67],H=240))
print("\nBY YEAR, fall shared by 67%+, next 24 h")
for y in range(2018,2027): print(line(f"  {y}",M[str(y)][fall[str(y)]>.67]))
print("\nFIRST hour of each moment only (one entry a moment, 3 days apart), 2018-26")
t=fall.index[(fall>.67).values]; k=[]; 
for u in t:
    if not k or u-k[-1]>pd.Timedelta(days=3): k.append(u)
F=pd.DataFrame({"24h":M.reindex(k),"5d":M5.reindex(k)})
for y,g in F.groupby(F.index.year): print(f"  {y}: {len(g)} moments, next 24 h {100*g['24h'].mean():+.2f} %, {int((g['24h']>0).sum())} up; 5 days {100*g['5d'].mean():+.2f} %, {int((g['5d']>0).sum())} up")
print("  worst five:",F["24h"].nsmallest(5).mul(100).round(1).to_dict())
