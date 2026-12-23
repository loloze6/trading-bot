"""Test 5, time and the live path: v28_24coins in `paper` on the real clock, Kraken's public candles (Futures and spot), a
made-up account (538 USD flat; no key, no order). Writes the run folder as the bot does, and timing.csv: per cycle, seconds
from the hour to the decision, of which fetching. Ends after the hour END."""
import sys, os, time, csv, json
from pathlib import Path
import pandas as pd
B="/tmp/claude-0/s/231149391540/scratchpad/v28/trading-bot"; sys.path.insert(0,B); os.chdir(B)
OUT=Path("/tmp/claude-0/s/231149391540/scratchpad/t5"); END=pd.Timestamp(sys.argv[1])
assert not any("KRAKEN" in k and "KEY" in k for k in os.environ)
from live import kraken, portfolio as pf
from live.portfolio_paper import PaperRun
P="portfolios/v28_24coins/portfolio.json"; p=pf.load(P); ex=kraken.make_exchange("real",with_keys=False); steps=kraken.instrument_steps(p.coins,ex)
F={"s":0.0}
class R(PaperRun):
    def _fetch(self,coin,since,now):
        t=time.time()
        try: return super()._fetch(coin,since,now)
        finally: F["s"]+=time.time()-t
    def cycle(self,h):
        F["s"]=0.0; t0=time.time(); super().cycle(h)
        with open(OUT/"timing.csv","a") as f: f.write(f"{h},{self._dec},{F['s']:.1f},{time.time()-t0:.1f},{len(self.fed)},{json.dumps({c:n for c,n in self.late.items() if n})!r}\n")
    def _orders(self,h,account,send=True):
        d=super()._orders(h,account,send); self._dec=(d-pd.Timestamp(h)).total_seconds(); return d
r=R(P,"paper_v28_here",ex,lambda:{"total":538.0,"positions":{c:0.0 for c in p.coins}},steps)
t=time.time(); r.launch(); print("launch seconds",round(time.time()-t),flush=True)
while True:
    h=pd.Timestamp(r.clock()).floor("h")+pd.Timedelta(hours=1)
    if h>END: break
    w=(h+pd.Timedelta(seconds=3)-pd.Timestamp(r.clock())).total_seconds()
    if w>0: time.sleep(w)
    try: r.cycle(h)
    except Exception as e: print("CYCLE FAILED",h,repr(e),flush=True)
r.stop(); print("end",flush=True)
