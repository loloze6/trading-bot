"""How under-invested is v28 when its books start empty? From the rehearsal's records (forecast, sized target, close per bar), the bot's own
HoldingPeriod and its 0.2 gate replayed for books started empty on several dates, against the books never stopped (the records)."""
import sys, os, json, re
import numpy as np, pandas as pd
from multiprocessing import Pool
S="/tmp/claude-0/s/231149391540/scratchpad/"; B=S+"v28/trading-bot"; sys.path.insert(0,B); os.chdir(B)
from core.holding_period import HoldingPeriod
from live import portfolio as pf
R=B+"/live_runs/stage5_mock_v28/session_01/records/"; p=pf.load("portfolios/v28_24coins/portfolio.json")
STARTS=[pd.Timestamp("2026-09-20")+pd.Timedelta(days=5*k) for k in range(15)]; N=20
def sim(f,t,c,hold,i0,n):
    h=HoldingPeriod(hold,0.2) if hold else None; a=0.0; sig=0.0; out=np.zeros(n)
    for k in range(n):
        i=i0+k
        if k:
            r=c[i]/c[i-1]-1; a=a*(1+r)/(1+a*r)
        g=t[i]
        if h: g=h.apply("x",f[i],g,a)
        s=f[i]/10
        if g!=a and (g==0.0 or abs(s-sig)>=0.2-1e-6 or abs(g-a)>=0.2-1e-6):
            a=g; sig=0.0 if g==0.0 else s
        out[k]=a
    return out
def one(j):
    s=p.strategies[j[0]]; coin=j[1]; m=re.search(r'"min_holding_bars": *(\d+)',open(s.config).read()); hold=int(m.group(1)) if m else None
    d=pd.read_csv(R+f"{s.name}/{coin}/record.csv",usecols=["timestamp","close","forecast","sizing_target_allocation","postRebalance_current_allocation"],parse_dates=["timestamp"])
    end=d.timestamp+pd.Timedelta(seconds=s.interval); d.index=end; d=d.iloc[:-1]
    f,t,c,y=(d[k].to_numpy(float) for k in ("forecast","sizing_target_allocation","close","postRebalance_current_allocation")); t=np.nan_to_num(t); f=np.nan_to_num(f)
    v=sim(f,t,c,hold,0,len(d)); w=538*s.weight*p.multiplier(coin)/24; grid=[]
    for D in STARTS:
        i0=int(d.index.searchsorted(D,side="right")); e=sim(f,t,c,hold,i0,min(len(d)-i0,int((N+1)*86400/s.interval)))
        for q in range(0,N+1):
            h=D+pd.Timedelta(days=q); i=int(d.index.searchsorted(h,side="right"))-1
            full=y[i]*w if i>=0 else 0.0; emp=e[i-i0]*w if i>=i0 else 0.0
            grid.append((D,q,coin,full,emp))
    return s.name,coin,float(np.abs(v-y).max()),int((np.abs(v-y)>0.01).sum()),len(d),grid
if __name__=="__main__":
    with Pool(3) as P: r=P.map(one,[(i,c) for i in range(36) for c in p.coins],chunksize=12)
    bad=[x for x in r if x[3]]; print("check: books simulated from the first day equal to the record:",len(r)-len(bad),"/",len(r),"bars off",sum(x[3] for x in bad),"of",sum(x[4] for x in r))
    print([(x[0][:20],x[1],round(x[2],2),x[3]) for x in bad][:6])
    g=pd.DataFrame([z for x in r for z in x[5]],columns=["D","q","coin","full","emp"]); g.to_pickle(S+"t5/empty.pkl")
    b=g.assign(F=g.full.abs(),M=(g.full-g.emp).abs()).groupby(["D","q"])[["F","M"]].sum(); n=g.groupby(["D","q","coin"])[["full","emp"]].sum(); n["gap"]=(n.full-n.emp).abs(); n["F"]=n.full.abs(); n["E"]=n.emp.abs(); n=n.groupby(["D","q"])[["F","E","gap"]].sum()
    t=pd.DataFrame({"books_missing_%":(b.M.groupby("q").sum()/b.F.groupby("q").sum()*100),"net_book_usd":n.F.groupby("q").mean(),"net_missing_usd":n.gap.groupby("q").mean(),"net_missing_%":n.gap.groupby("q").sum()/n.F.groupby("q").sum()*100,"worst_start_%":(n.gap/n.F).groupby("q").max()*100}); print(t.round(1).to_string())
