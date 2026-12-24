"""When does Kraken give the hour that just ended? From 1 s after the hour, each coin's Futures candle and spot candle asked until both are there (as
live/candles.py asks them). probe.py HOUR... ; prints per hour the slowest coin, and every coin above 5 s."""
import sys, os, time; S="/tmp/claude-0/s/231149391540/scratchpad/"; B=S+"t5v28/trading-bot"; sys.path.insert(0,B); os.chdir(B)
import pandas as pd
from live import kraken, portfolio as pf
p=pf.load("portfolios/v28_24coins/portfolio.json"); ex=kraken.make_exchange("real",with_keys=False); ex.load_markets(); spot=kraken.make_spot(); spot.load_markets()
for a in sys.argv[1:]:
    h=pd.Timestamp(a); w=(h+pd.Timedelta(seconds=1)-kraken.utc_now()).total_seconds()
    if w<0: print(a,"already passed"); continue
    time.sleep(w); left={(k,c) for c in p.coins for k in ("futures","spot")}; got={}; asked={}
    while left and (kraken.utc_now()-h).total_seconds()<300:
        for k,c in sorted(left):
            now=kraken.utc_now(); 
            try: r=kraken.fetch_completed_candles(ex,c,3600,h-pd.Timedelta(hours=1),now) if k=="futures" else kraken.fetch_spot_volume(spot,c,h-pd.Timedelta(hours=1),now)
            except Exception as e: print("ERR",k,c,type(e).__name__,flush=True); continue
            asked[k,c]=asked.get((k,c),0)+1
            if len(r): got[k,c]=(kraken.utc_now()-h).total_seconds()
        left-=set(got)
        if left: time.sleep(1)
    for k in ("futures","spot"):
        g={c:round(t,1) for (q,c),t in got.items() if q==k}; first=sum(1 for c in g if asked[k,c]==1); print(a,k,"there:",len(g),"of 24; at the first request:",first,"; needed more requests:",{c:(t,asked[k,c]) for c,t in g.items() if asked[k,c]>1},"; missing after 300 s:",[c for q,c in left if q==k],flush=True)
    print(a,"all in after",round(max(got.values()),1),"s",flush=True)
