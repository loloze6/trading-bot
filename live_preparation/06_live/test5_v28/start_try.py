"""v28's 24 records of one strategy at the 'launch' 2026-12-23 00:00 for a start of records N days before (0 = empty, today's rule), on the
rehearsal's recorded candles. usage: start_try.py STRATEGY_INDEX DAYS_BEFORE"""
import sys, os, time
import pandas as pd
i, n = int(sys.argv[1]), int(sys.argv[2]); S="/tmp/claude-0/s/231149391540/scratchpad/"; B=S+"v28/trading-bot"; sys.path.insert(0,B); os.chdir(B)
import logging; logging.disable(logging.CRITICAL)
from live import portfolio as pf
from live.portfolio_run import Slot, Fed, warmup_start, _with_end, reads_other_coins, other_coins_rows
from strategies.main_strategy import AdvancedStrategy
p=pf.load("portfolios/v28_24coins/portfolio.json"); s=p.strategies[i]; T=pd.Timestamp("2026-12-23 00:00"); cut=T-pd.Timedelta(days=n)
req=AdvancedStrategy(config_path=str(s.config)).required_bars; day=pd.Timestamp(warmup_start(cut,req,s.interval)); C=B+"/live_runs/stage5_mock_v28/session_01/candles/"
D={c:_with_end(pd.read_csv(C+f"{c}.csv",parse_dates=["timestamp"]),3600) for c in p.coins}; o=reads_other_coins(s); out=[]; t=0
for c in p.coins:
    r=D[c][D[c].timestamp>=day].reset_index(drop=True); fe=other_coins_rows(c,list(p.coins),s.interval,D.get,day,T) if o else None
    f=Fed(Slot(s,c,3600,S+f"t5/try/{n}/{i}/{c}",r,fe,list(p.coins)),cut); a=time.time(); f.advance(T); t+=time.time()-a
    st=f.inst.parts["portfolio_state_tracker"].states; L=st[-1] if st else {}
    out.append((n,s.name,c,s.weight,p.multiplier(c),f.units,f.value,L.get("postRebalance_current_allocation",0.0),L.get("sizing_target_allocation"),r.close.iloc[-1]))
pd.DataFrame(out,columns=["days","strategy","coin","weight","mult","units","value","alloc","target","close"]).to_csv(S+f"t5/try/{n}_{i}.csv",index=False)
print(n,i,s.bar if hasattr(s,"bar") else s.interval,round(t,1),"seconds",flush=True)
