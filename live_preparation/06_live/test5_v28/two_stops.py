"""The memory repair at the two special stops, once rows are packed (more than 100 decided bars): a live run on the fake Kraken, (a) stopped by the
safety stop, (b) stopped keeping its positions, then started again. two_stops.py TREE OUT with|without (without: the same code, the repair off)"""
import importlib.util, json, os, sys
from pathlib import Path
B=Path(sys.argv[1]).resolve()/"trading-bot"; out=Path(sys.argv[2]).resolve(); out.mkdir(parents=True,exist_ok=True); sys.path.insert(0,str(B)); os.chdir(B)
s=importlib.util.spec_from_file_location("t",B/"tests/test_live_portfolio.py"); t=importlib.util.module_from_spec(s); s.loader.exec_module(t)
import live.instance as I
from live import kraken
from live.portfolio_run import Fed
from live.portfolio_paper import PaperRun, KEEP
if sys.argv[3]=="without": I.CompactStates=list; Fed.drop_fed=lambda self: None
def run(name,portfolio,clock,ex,account):
    return PaperRun(portfolio,name,ex,account,{"BTCUSD":0.0001,"ETHUSD":0.001},clock=clock,sleep=clock.sleep,root=out/"runs",send=lambda c,q: kraken.send_market_order(ex,c,q))
def packed(r): return max(len(getattr(u.inst.parts["portfolio_state_tracker"].states,"_packed",[])) for u in r.instances), max(len(u.inst.parts["portfolio_state_tracker"].states) for u in r.instances)
# (a) the safety stop: the account's total falls by half at the 230th cycle
p=t._three_strategies(out/"a"); d=json.loads(p.read_text()); d["stop_fall"]=0.4; p.write_text(json.dumps(d))
clock=t.Clock("2025-05-20 14:20:07"); ex=t.TradingKraken(clock,None)
def account():
    a=ex.account(); k=getattr(r,"cycles",0) if "r" in globals() else 0
    return dict(a,total=a["total"]*(0.5 if k>=230 else 1.0))
r=run("safety",p,clock,ex,account); r.run(max_cycles=400); print("safety stop: tripped",r.tripped,"cycles",r.cycles,"packed blocks, longest record",packed(r),"left",r.left_open)
assert r.tripped is not None and r.cycles<400
# (b) stop and keep, then the same run again
p=t._three_strategies(out/"b"); clock=t.Clock("2025-05-20 14:20:07"); ex=t.TradingKraken(clock,None)
r=run("keep",p,clock,ex,ex.account); orig=PaperRun.cycle
def cyc(self,h):
    orig(self,h)
    if self.cycles==N: (self.run_dir/KEEP).touch()
PaperRun.cycle=cyc; N=230; r.run(max_cycles=230); print("stop and keep: kept",r.kept,"packed",packed(r),"held",{k:round(v,4) for k,v in ex.positions.items()}); assert r.kept
N=10**9; r=run("keep",p,clock,ex,ex.account); r.run(max_cycles=130); print("started again: cycles",r.cycles,"packed",packed(r))
