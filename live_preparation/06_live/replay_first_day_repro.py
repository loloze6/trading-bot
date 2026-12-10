"""Stage 6, the nightly check's false broken of 2026-12-10, reproduced (06_live.md, run log): Find a start where a daily record holds a position after its first day; run the old and the new P1 on it."""
import importlib.util, json, sys, os
from pathlib import Path
BOT = Path("/home/user/trading-bot/trading-bot"); sys.path.insert(0, str(BOT)); os.chdir(BOT)
spec = importlib.util.spec_from_file_location("t", BOT / "tests" / "test_live_portfolio.py")
t = importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
import pandas as pd
from live.portfolio_paper import PaperRun
from live.proof.portfolio_proof import p1_replay as new_p1
sp = importlib.util.spec_from_file_location("old", sys.argv[2]); old = importlib.util.module_from_spec(sp); sp.loader.exec_module(old)
out = Path(sys.argv[1])
for day in pd.date_range("2025-03-01", "2025-06-30", freq="5D"):
    d = out / str(day.date()); d.mkdir(parents=True, exist_ok=True)
    clock = t.Clock(str(day.date()) + " 15:50:07")
    run = PaperRun(t._three_strategies(d), "paper", t.ClockedKraken(clock),
                   lambda: {"total": 538.0, "positions": {"BTCUSD": 0.0, "ETHUSD": 0.0}},
                   {"BTCUSD": 0.0001, "ETHUSD": 0.001}, clock=clock, sleep=clock.sleep, root=d / "runs")
    t._cycles(run, clock, 9)                     # 16:00 .. 00:00: the first daily decision, as live
    held = [r for r in (run.dir / "records").glob("*_1d/*/record.csv")
            if float(pd.read_csv(r)["postRebalance_current_allocation"].iloc[-1] or 0) != 0]
    if not held:
        continue
    pf = json.loads((run.run_dir / "portfolio.json").read_text())
    o, n = old.p1_replay(run.run_dir, pf), new_p1(run.run_dir, pf)
    print(json.dumps({"start": str(day.date()), "daily records holding a position": [r.parent.name for r in held],
                      "old check identical": f"{sum(x['identical'] for x in o)} of {len(o)}",
                      "new check identical": f"{sum(x['identical'] for x in n)} of {len(n)}",
                      "old first difference": next((x['first_difference']['ours'][:90] for x in o if not x['identical']), None)}))
    break
