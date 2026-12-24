"""Test 5: v28 on the live path (paper), hours replayed one after the other. The clock is set back and jumps to the next hour + 3 s; inside a
cycle it runs at real speed. night.py MODE TREE START END OUT
 real:   every hour's candles asked to Kraken (Futures and spot), as live: the decision's time. Not covered: how soon Kraken publishes the hour.
 cached: candles served from memory: the memory's growth over many days."""
import sys, os, time, json, resource, gc
from pathlib import Path
import pandas as pd
mode, tree, start, end, out = sys.argv[1], Path(sys.argv[2]).resolve(), pd.Timestamp(sys.argv[3]), pd.Timestamp(sys.argv[4]), Path(sys.argv[5]).resolve()
B=tree/"trading-bot"; sys.path.insert(0,str(B)); os.chdir(B); out.mkdir(parents=True,exist_ok=True)
from live import kraken, portfolio as pf
from live.portfolio_paper import PaperRun
P="portfolios/v28_24coins/portfolio.json"; p=pf.load(P); ex=kraken.make_exchange("real",with_keys=False); steps=kraken.instrument_steps(p.coins,ex); spot=kraken.make_spot()
class Clock:
    def __init__(s,t): s.o=pd.Timestamp(t)-kraken.utc_now()
    def __call__(s): return kraken.utc_now()+s.o
    def to(s,t): s.o=pd.Timestamp(t)-kraken.utc_now()
clock=Clock(start)
if mode=="cached":
    since=pd.Timestamp("2026-12-01"); now=pd.Timestamp("2026-12-24"); F={}; V={}
    for c in p.coins:
        d=kraken.fetch_completed_candles(ex,c,3600,since,now); F[kraken.ccxt_symbol(c)]=[[int(t.value//10**6),*r] for t,*r in d.itertuples(index=False)]
        v=spot.fetch_ohlcv(f"{c[:-3]}/USD","1h",since=int(since.timestamp()*1000),limit=720); V[f"{c[:-3]}/USD"]=v
    def serve(D): return lambda symbol,timeframe=None,since=None,limit=2000,params=None: [r for r in D[symbol] if r[0]>=since-since%3_600_000 and r[0]<=clock().timestamp()*1000][:limit]
    ex.fetch_ohlcv=serve(F); spot.fetch_ohlcv=serve(V)
X={"s":0.0}
class R(PaperRun):
    def _fetch(self,coin,since,now):
        t=time.time()
        try: return super()._fetch(coin,since,now)
        finally: X["s"]+=time.time()-t
    def _orders(self,h,account,send=True):
        d=super()._orders(h,account,send); self.dec=(d-pd.Timestamp(h)).total_seconds(); return d
def rss(): return int([l for l in open("/proc/self/status") if l.startswith("VmRSS")][0].split()[1])/1024
kw={"spot":spot}
r=R(P,"night",ex,lambda:{"total":538.0,"positions":{c:0.0 for c in p.coins}},steps,clock=clock,root=out,**kw)
# the folder's history ends 2026-12-22: a start before its end reads it up to the clock (Joined.history)
t=time.time(); r.launch(); print("launch seconds",round(time.time()-t),"MB",round(rss()),flush=True)
h=start.floor("h")+pd.Timedelta(hours=1); f=open(out/"timing.csv","w")
while h<=end:
    clock.to(h+pd.Timedelta(seconds=3)); X["s"]=0.0; t=time.time()
    try: r.cycle(h)
    except Exception as e: print("CYCLE FAILED",h,repr(e)[:300],flush=True); h+=pd.Timedelta(hours=1); continue
    f.write(f"{h},{r.dec:.1f},{X['s']:.1f},{time.time()-t:.1f},{sum(u.inst.decided for u in r.fed)},{sum(1 for n in r.late.values() if n)},{rss():.0f}\n"); f.flush(); h+=pd.Timedelta(hours=1)
r.stop() if mode=="stop" else None
print("end; peak MB",round(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss/1024),"late alerts",r.late and {c:n for c,n in r.late.items() if n},flush=True)
