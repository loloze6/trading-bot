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
print("NEIGHBOURS, next 24 h, 2018-21 || 2022-26 (ordinary 24 h:",f"{100*fwd[24]['2018':'2021'].mean():+.2f} || {100*fwd[24]['2022':].mean():+.2f} %)")
G=[]
for sh in (.5,.67,.8,.9):
    for mn in (0,.03,.06):
        for gap in (72,24):
            f=((hot&(d24<-mn)).sum(axis=1)/n)>sh; k=firsts(f,gap); a,b=fwd[24].reindex(k[k<"2022"]),fwd[24].reindex(k[k>="2022"]); G.append(b.mean())
            print(f" share>{sh:.0%} fall>{mn:.0%} gap {gap}h: {st(a)} || {st(b)}")
print("neighbours above the ordinary day since 2022:",sum(x>fwd[24]['2022':].mean() for x in G),"of",len(G))
k=firsts(fall>.67); print("\nHOW LONG TO HOLD (main sign)")
for H,v in fwd.items(): print(f" {H:3d} h: 2018-21 {st(v.reindex(k[k<'2022']))} || 2022-26 {st(v.reindex(k[k>='2022']))}")
m30=(P/P.shift(720)-1); mk=m30.mean(axis=1); lead=m30["BTCUSD"]-m30.drop(columns="BTCUSD").mean(axis=1); dep=d24.mean(axis=1); prev=pd.Series(np.r_[np.nan,np.diff(k)/np.timedelta64(1,"D")],index=k)
print("\nWHICH FALLS COME BACK (next 24 h)")
for nm,c in {"market up over 30 days":mk.reindex(k)>0,"bitcoin ahead over 30 days":lead.reindex(k)>0,"fall deeper than 6 %":dep.reindex(k)<-.06,"no other such fall in 10 days":~(prev<10)}.items():
    for era,e in (("2018-21",k<"2022"),("2022-26",k>="2022")): print(f" {nm:32s} {era} YES {st(fwd[24].reindex(k[e&c.values]))} | NO {st(fwd[24].reindex(k[e&~c.values]))}")
x=fwd[24].reindex(k[k>="2022"]).dropna()-.0019; yrs=4.67
print(f"\nTWO FACTORS since 2022: {len(x)/yrs:.0f} times a year, net {100*x.mean():+.2f} % each -> {100*x.sum()/yrs:+.0f} % of the account a year, {100*x.sum()/(yrs*365):+.3f} % a day at one account; worst {100*x.min():.1f} %; without its 5 best {100*x.drop(x.nlargest(5).index).mean():+.2f} %")
x.rename("net").to_csv("falls_moments.csv")
