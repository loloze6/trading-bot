"""Work 19, part B: why 24 old days of 016-03 did not come back: the old warm-up counted calendar days, today's counts bars.   VENV_PYTHON -W ignore whole/warmup_proof.py
Its python (/root/whole/warm/py) starts run_protocol.py through old_rule.py, copied below as comments, which puts the old load back in that process only; no file of the engine is changed.
Result (2026-12-25, 10:55 Paris): old rule: 0 of 483 days differ from the old record, 24 from the new; today's rule: 24 and 0. 9 of the 460 windows had under 2,400 bars in 121 calendar days.
Why this cannot leak: only days before a window are loaded, one length or the other."""
# import sys, os, runpy, datetime
# sys.path[:0] = [os.getcwd(), os.path.dirname(os.getcwd())]
# import core.launcher as L
# H = int(os.environ["OLD_HOURS"])
# L._warmup_fetch_start = lambda dm, symbol, exchange, start, bars, interval: (datetime.datetime.strptime(start, "%Y-%m-%d") - datetime.timedelta(hours=H)).strftime("%Y-%m-%d")
# sys.argv = sys.argv[1:]; runpy.run_path(sys.argv[0], run_name="__main__")
import os,sys,json,shutil,subprocess;os.environ["PRICE_SERIES"]="spot"
from pathlib import Path;import pandas as pd
CS=Path('/root/whole/lean/strategy_designer_v2/steps_cards');S=Path('/home/user/trading-bot/strategy_designer_v2/steps_cards')
sys.path[:0]=[str(CS/'orchestration/common_record/helper'),str(S/'runs/f4_live_backtest')]
import common_record as cr;from live_backtest import book_days
W=json.loads(cr.WINDOWS.read_text());C=cr.coins.common_record_coins();r,i='std_time_pilot_run','016-03_up-jump-price-reversal.g1_late-evening-utc-rebound.d2_volatile-evening-fall-rebound_1h'
cfg=cr.find_plan(r,i,CS)[0].with_name(i+'_config.json');old=book_days(S/'04_backtest'/r/'common/backtests'/i,C);wi=pd.Series({d:k for k,w in enumerate(W,1) for d in pd.date_range(w['test']['start'],w['test']['end'])})
new=pd.read_csv(S/f'runs/study_1m/fast/whole/days/B/{r}__{i}.csv.gz',parse_dates=['day'])
def cmp(a,b): j=a.merge(b,on=['day','coin'],suffixes=('','_o'));j['w']=j.day.map(wi);d=((j.ret-j.ret_o).abs()>1e-5)|((j.prev_pos-j.prev_pos_o).abs()>1e-5);return {f'{c} w{w}':f'{int(x.sum())} of {len(x)} differ' for (c,w),x in d.groupby([j.coin,j.w])}
for lab,h in (('old rule: 2882 hours of calendar',2882),('rule of today',None)):
    if h: os.environ['OLD_HOURS']=str(h)
    else: os.environ.pop('OLD_HOURS',None)
    D=Path('/root/whole/warm/out');shutil.rmtree(D,ignore_errors=True);D.mkdir();(D/'config.json').write_bytes(cfg.read_bytes())
    for c,ks in (('BTC',[1]),('LTC',[3,5]),('DOGE',[15])):
        ok,bad=cr.rb.run_part('/root/whole/warm/py',cfg,cr.rb.protocol(sys.executable,c+'USD','1h',None,[W[k-1] for k in ks],[x+'USD' for x in C]),ks,D/(c+'USD'),D/(c+'USD')/'windows')
        if bad: print(c,bad)
    subprocess.run([sys.executable,str(CS/'04_backtest/helper/chart_files.py'),str(D)],check=True);n=book_days(D,C)
    print(lab,'| against the old record',cmp(n,old),'| against the new one',cmp(n,new),flush=True)
# how many windows had too few bars under the old rule
need=cr.coins.plan_warmup(sys.executable,cfg,'1h')//3600;z=cr.coin_windows(W,C,cr.coins.usable,need*3600,None,'1h');import bisect,datetime as dt;sh=[]
for c in C:
    b=cr.coins.bar_periods(c,'1h')
    for k in z[c][0]:
        t0=dt.datetime.fromisoformat(W[k-1]['test']['start']);lo=dt.datetime.combine((t0-dt.timedelta(hours=2882)).date(),dt.time());n=bisect.bisect_left(b,t0)-bisect.bisect_left(b,lo)
        if n<need: sh.append(f'{c} w{k}: {n}')
print('bars needed',need,'| windows where 121 calendar days hold fewer:',len(sh),sh)
