import sys,numpy as np,pandas as pd,json
from pathlib import Path
C=Path.cwd(); S=sys.argv[1]
sys.path.insert(0,str(C/"orchestration/combine/helper")); sys.path.insert(0,str(C/"common"))
import update as up, combine as cb
L=pd.read_pickle(S+"/h2h.pkl").dropna()
rows={r["key"]:r for r in json.load(open(cb.REG/"books.json"))}
w={b["key"]:b["weight"] for b in json.load(open(up.PORTFOLIOS/"v8/portfolio.json"))["books"]}
h=up.holding_coin_days(w,rows).groupby(level="day").mean().dropna(); h=h.reindex(L.index).fillna(0)
rng=np.random.default_rng(1)
for n in (60,110,180,365):
    tot=lambda x:np.expm1(np.log1p(x).rolling(n).sum()).dropna()
    H=tot(h); hs=(h.rolling(n).mean()/h.rolling(n).std()).dropna()
    for v in("v8","v27"):
        x=L[v]; R=tot(x); sh=(x.rolling(n).mean()/x.rolling(n).std()).dropna()
        for lab,a in(("all","2016"),("2022+","2022-06")):
            r,q,hh,hq=R[a:],sh[a:],H[a:],hs[a:]
            print(n,v,lab,"p10 %.1f%% p5 %.1f%%"%(100*R.quantile(.1),100*R.quantile(.05)),"| below p10 %.0f%%"%(100*(r<R.quantile(.1)).mean()),"| return<holding %.0f%%"%(100*(r<hh).mean()),"| sharpe<holding %.0f%%"%(100*(q<hq).mean()),"| loses %.0f%%"%(100*(r<0).mean()))
        # power: the edge gone (mean 0) or half gone, same swings; blocks of 10 days
        for e,lab in((0,"edge gone"),(.5,"half")):
            y=(x-x.mean()*(1-e)).to_numpy(); m=len(y)//10*10; B=y[:m].reshape(-1,10); k=-(-n//10)
            sim=np.array([np.expm1(np.log1p(B[rng.integers(0,len(B),k)].ravel()[:n]).sum()) for _ in range(4000)])
            print("    ",v,n,lab,"caught by p10 %.0f%%"%(100*(sim<R.quantile(.1)).mean()),"by p10-or-loss %.0f%%"%(100*(sim<max(0,R.quantile(.1))).mean()))
