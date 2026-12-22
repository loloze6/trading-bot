import sys,json,io,re,contextlib,collections,os
from pathlib import Path
C=Path(__file__).resolve().parents[2]; T=C.parents[1]/"trading-bot"  # stage 1 of common/path_to_live.md on every candidate; run with VENV_PYTHON
for p in(T,C/"orchestration/combine/helper",C/"common",C/"orchestration/common_record/helper",C/"04_backtest/helper"): sys.path.insert(0,str(p))
import update as u, combine as cb, common_record as cr
rows={r["key"]:r for r in json.load(open(cb.REG/"books.json"))}
cand=json.load(open(u.PORTFOLIOS/"v27/portfolio.json"))["candidates"]; held={b["key"] for b in json.load(open(u.PORTFOLIOS/"v27/portfolio.json"))["books"]}
os.chdir(T)
from strategies.main_strategy import AdvancedStrategy
n={"1h":(24,3600),"4h":(6,14400),"1d":(1,86400)}; W=[]; feeds=collections.Counter(); hf=collections.Counter(); bad=[]
for k in cand:
    try:
        r=rows[k]; plan=cr.find_plan(r["run"],r["id"])[0]; bar=re.search(r"(?m)^data-bar:\s*(\S+)",plan.read_text()).group(1)
        with contextlib.redirect_stdout(io.StringIO()): s=AdvancedStrategy(config_path=str(plan.with_name(r["id"]+"_config.json")),candle_interval_seconds=n[bar][1],ignore_max_bars=None)
        W.append((2*s.required_bars/n[bar][0],k in held,k.split("__")[1][:60])); f=tuple(getattr(s,"required_feeds",()) or ()); feeds[f]+=1
        if k in held: hf[f]+=1
    except Exception as e: bad.append((k[:50],repr(e)[:90]))
W.sort(reverse=True); print(len(W),"bad",len(bad),bad[:3]); print("over 962:",sum(w>962 for w,_,_ in W),"over 1342:",sum(w>1342 for w,_,_ in W),"over 1735:",sum(w>1735 for w,_,_ in W)); print(W[:12]); print("feeds candidates",dict(feeds)); print("feeds held",dict(hf))
