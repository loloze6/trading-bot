"""Where the memory goes: one strategy, 6 coins, start 2026-09-01, fed to the rehearsal's end. mem.py STRATEGY_INDEX"""
import sys, os, gc, pickle
import pandas as pd
i=int(sys.argv[1]); S="/tmp/claude-0/s/231149391540/scratchpad/"; B=S+"v28/trading-bot"; sys.path.insert(0,B); os.chdir(B)
import logging; logging.disable(logging.CRITICAL)
from live import portfolio as pf
from live.portfolio_run import Slot, Fed, warmup_start, _with_end, reads_other_coins, other_coins_rows
from strategies.main_strategy import AdvancedStrategy
def rss():
    gc.collect(); return int([l for l in open("/proc/self/status") if l.startswith("VmRSS")][0].split()[1])/1024
seen=set()
def deep(o):
    st=[o]; t=0
    while st:
        x=st.pop()
        if id(x) in seen: continue
        seen.add(id(x)); t+=sys.getsizeof(x)
        if isinstance(x,dict): st+=list(x.keys())+list(x.values())
        elif isinstance(x,(list,tuple,set)): st+=list(x)
    return t/2**20
p=pf.load("portfolios/v28_24coins/portfolio.json"); s=p.strategies[i]; cut=pd.Timestamp("2026-09-01"); T=pd.Timestamp("2026-12-23")
req=AdvancedStrategy(config_path=str(s.config)).required_bars; day=pd.Timestamp(warmup_start(cut,req,s.interval)); C=B+"/live_runs/stage5_mock_v28/session_01/candles/"
cs=list(p.coins)[:6]; o=reads_other_coins(s); D={c:_with_end(pd.read_csv(C+f"{c}.csv",parse_dates=["timestamp"]),3600) for c in (p.coins if o else cs)}
r0=rss(); F=[]
for c in cs:
    r=D[c][D[c].timestamp>=day].reset_index(drop=True); F.append(Fed(Slot(s,c,3600,S+f"t5/mem/{i}/{c}",r,other_coins_rows(c,list(p.coins),s.interval,D.get,day,T) if o else None,list(p.coins)),cut))
r1=rss()
for f in F: f.advance(cut)
r2=rss()
for f in F: f.advance(T)
r3=rss(); f=F[0]; st=f.inst.parts["portfolio_state_tracker"].states
rows=f.rows.memory_usage(deep=True,index=True).sum()/2**20
print(i,s.interval//3600,"h warm-up from",day.date(),"rows/instance %.2f MB"%rows,"| MB per instance: made %.2f, warm-up %.2f, 113 days %.2f"%((r1-r0)/6,(r2-r1)/6,(r3-r2)/6),"| states",len(st),"%.2f MB"%deep(st),"keys",len(st[-1]),flush=True)
a={}
for k,v in list(f.inst.parts.items())+[("bot",f.inst.bot)]:
    for n,x in getattr(v,"__dict__",{}).items():
        if isinstance(x,(list,dict,pd.DataFrame)) and len(x)>50 or type(x).__name__ in("deque","DataBuffer","RingBuffer"): a[f"{k}.{n}"]=(type(x).__name__,len(x) if hasattr(x,"__len__") else getattr(x,"size",None))
print("   big holders:",a)
