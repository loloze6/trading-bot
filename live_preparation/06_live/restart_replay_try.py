"""The replay start tried off the host (02_restart_plan.md): one strategy of v8, 24 records, batch-fed to the restart of 2026-12-21 14:00, then hourly to 12-22 00:00.
 START_OF_RECORDS: the launch (today: empty), or an earlier date (a replay start). Compared with s1_records.csv (restart_repro.py, never stopped).
TRY_DIR: a folder holding out2/candles (restart_repro.py). usage: restart_replay_try.py STRATEGY_INDEX START_OF_RECORDS LABEL"""
import sys, os, time, json
import pandas as pd
i, start, label = int(sys.argv[1]), pd.Timestamp(sys.argv[2]), sys.argv[3]
S=os.environ["TRY_DIR"]+"/"; B=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),"..","..","trading-bot")); sys.path.insert(0,B); os.chdir(B)
import logging; logging.disable(logging.CRITICAL)
from live import portfolio as pf
from live.portfolio_run import Slot, Fed, warmup_start, _with_end, reads_other_coins
from strategies.main_strategy import AdvancedStrategy
p=pf.load("portfolios/v8_24coins/portfolio.json"); s=p.strategies[i]; launch=pd.Timestamp("2026-12-21 14:00")
assert not reads_other_coins(s)
cut=start.floor(f"{s.interval}s"); req=AdvancedStrategy(config_path=str(s.config)).required_bars; day=pd.Timestamp(warmup_start(cut,req,s.interval))
out=[]; t0=time.time(); tl=0
for c in p.coins:
    d=pd.read_csv(S+f"out2/candles/{c}.csv",parse_dates=["timestamp"]); d=d[d.timestamp>=day].reset_index(drop=True)
    f=Fed(Slot(s,c,3600,S+f"try/{label}/{i}/{c}",_with_end(d,3600)),cut)
    a=time.time(); f.advance(launch); tl+=time.time()-a
    for h in pd.date_range(launch,"2026-12-22 00:00",freq="h"):
        f.advance(h); st=f.inst.parts["portfolio_state_tracker"].states
        out.append((label,s.name,c,h,f.units,f.value,st[-1]["postRebalance_current_allocation"] if st else 0.0))
pd.DataFrame(out,columns=["label","strategy","coin","hour","units","value","alloc"]).to_csv(S+f"try/{label}_{i}.csv",index=False)
print(label,i,s.name[:22],s.interval,"warm-up day",day.date(),"seconds to launch, 24 coins:",round(tl,1),flush=True)
