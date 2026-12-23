"""The switch and the way back, off the host: on one fake Kraken account, a v8 run (3 of its strategies), stopped keeping its positions; a new run on
3 of v28's strategies (Futures candles: the joined series is exercised by the real-clock run); stopped keeping; the v8 run started again, same name.
there_and_back.py TREE OUT"""
import importlib.util, json, os, shutil, sys, csv
from pathlib import Path
B=Path(sys.argv[1]).resolve()/"trading-bot"; out=Path(sys.argv[2]).resolve(); shutil.rmtree(out,ignore_errors=True); out.mkdir(parents=True); sys.path.insert(0,str(B)); os.chdir(B)
s=importlib.util.spec_from_file_location("t",B/"tests/test_live_portfolio.py"); t=importlib.util.module_from_spec(s); s.loader.exec_module(t)
from live import kraken
from live.portfolio_paper import PaperRun, KEEP
clock=t.Clock("2025-05-20 14:20:07"); ex=t.TradingKraken(clock,None); ST={"BTCUSD":0.0001,"ETHUSD":0.001}
v8=t._three_strategies(out/"v8")
src=B/"portfolios/v28_24coins"; d=json.loads((src/"portfolio.json").read_text()); f=out/"v28"; (f/"strategies").mkdir(parents=True)
keep=[x for x in d["strategies"] if Path(x["config"]).name.startswith(("018-05","028-04","074-01"))]; [shutil.copyfile(src/x["config"],f/x["config"]) for x in keep]; d.pop("price_series")
(f/"portfolio.json").write_text(json.dumps(dict(d,coins=["BTCUSD","ETHUSD"],strategies=keep))); v28=f/"portfolio.json"
orig=PaperRun.cycle
def cyc(self,h):
    before=dict(ex.positions); orig(self,h)
    if self.cycles==1: print("   first hour",h,"held",{k:round(v,4) for k,v in before.items()},"orders",{c:round(o[2],4) for c,o in self.last_orders.items() if o[2]},"then",{k:round(v,4) for k,v in ex.positions.items()},flush=True)
    if self.cycles==N: (self.run_dir/KEEP).touch()
    if self.p.folder.name=='live_v28' and self.cycles>=30 and any(abs(v)>1e-9 for v in ex.positions.values()): (self.run_dir/KEEP).touch(); raise KeyboardInterrupt      # stopped while v28 holds
PaperRun.cycle=cyc
for name,p,n in (("live_v8",v8,130),("live_v28",v28,400),("live_v8",v8,40)):
    N=n; r=PaperRun(p,name,ex,ex.account,ST,clock=clock,sleep=clock.sleep,root=out/"runs",send=lambda c,q: kraken.send_market_order(ex,c,q)); print(name,"starts"); r.run(max_cycles=n)
    bad=[x for x in csv.DictReader(open(r.dir/"fills.csv")) if x["error"]] if (r.dir/"fills.csv").exists() else []
    print("  ",r.dir.name,"cycles",r.cycles,"kept",r.kept,"refused orders",len(bad),"held at the stop",{k:round(v,4) for k,v in ex.positions.items()},"broken",json.loads((r.run_dir/"alerts.json").read_text())["broken"],flush=True)
