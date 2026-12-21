import sys,json
from pathlib import Path
import numpy as np,pandas as pd
S=Path.cwd()
for p in("orchestration/forward_record/helper","common","orchestration/combine/helper"): sys.path.insert(0,str(S/p))
import forward_record as fr
N="fresh_dates_2026-09-01_filled"; out=S/"orchestration/combine/final_tests"/N
F={v:json.loads((out/v/"frozen.json").read_text()) for v in("v8","v27")}
ch={b["key"]:fr.engine_dir(b,v,S/"04_backtest"/N/v)/"chart_bars.csv.gz" for v in F for b in F[v]["books"]}
w=dict((b["key"],b["weight"]) for b in F["v8"]["books"]); c=[k for k in ch if "sharpest-unrecovered" in k][0]
def p(w):
    x=fr.keep_forward(fr.portfolio_and_holding(w,{k:ch[k] for k in w}),F["v8"]["start_day"]).portfolio; return x[x.index<"2026-12-20"]
for l,ww in(("v8",w),("v8+1",{**w,c:0.1667}),("alone",{c:0.1667})):
    x=p(ww); e=(1+x).cumprod(); print(l,len(x),"ret %.2f%% sh %.2f fall %.2f%%"%(100*(e.iloc[-1]-1),x.mean()/x.std()*365**.5,100*(e/np.maximum(e.cummax(),1)-1).min()), "last32 %.2f%%"%(100*((1+x["2026-11-18":]).prod()-1)))
