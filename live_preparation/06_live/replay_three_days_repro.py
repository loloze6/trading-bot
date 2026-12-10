"""Stage 6, the same run extended to 3 daily decisions: old and new check, and one position changed by hand (06_live.md, run log). Args: OUT_DIR OLD_PROOF_PY."""
import importlib.util, json, sys, os
from pathlib import Path
BOT = Path("/home/user/trading-bot/trading-bot"); sys.path.insert(0, str(BOT)); os.chdir(BOT)
spec = importlib.util.spec_from_file_location("t", BOT / "tests" / "test_live_portfolio.py")
t = importlib.util.module_from_spec(spec); spec.loader.exec_module(t)
import pandas as pd
from live.portfolio_paper import PaperRun
from live.proof.portfolio_proof import p1_replay as new_p1
sp = importlib.util.spec_from_file_location("old", sys.argv[2]); old = importlib.util.module_from_spec(sp); sp.loader.exec_module(old)
d = Path(sys.argv[1]); d.mkdir(parents=True, exist_ok=True)
clock = t.Clock("2025-03-11 15:50:07")
run = PaperRun(t._three_strategies(d), "paper", t.ClockedKraken(clock),
               lambda: {"total": 538.0, "positions": {"BTCUSD": 0.0, "ETHUSD": 0.0}},
               {"BTCUSD": 0.0001, "ETHUSD": 0.001}, clock=clock, sleep=clock.sleep, root=d / "runs")
t._cycles(run, clock, 9 + 48)                    # 3 daily decisions: 2 compared while running
pf = json.loads((run.run_dir / "portfolio.json").read_text())
daily = sorted((run.dir / "records").glob("*_1d/*/record.csv"))
held = [r.parent.name for r in daily if (pd.read_csv(r)["postRebalance_current_allocation"].fillna(0) != 0).any()]
o, n = old.p1_replay(run.run_dir, pf), new_p1(run.run_dir, pf)
res = {"daily bars": {r.parent.name: len(r.read_text().splitlines()) - 1 for r in daily}, "daily records holding a position": held,
       "old check": f"{sum(x['identical'] for x in o)} of {len(o)}", "new check": f"{sum(x['identical'] for x in n)} of {len(n)}"}
rec = daily[0]; lines = rec.read_text().splitlines(); head = lines[0].split(","); row = lines[1].split(",")
i = head.index("postRebalance_current_allocation"); row[i] = str(float(row[i] or 0) + 0.1)
rec.write_text("\n".join([lines[0], ",".join(row)] + lines[2:]) + "\n")
n2 = new_p1(run.run_dir, pf)
res["one position changed by hand in a daily record (first bar)"] = f"{sum(x['identical'] for x in n2)} of {len(n2)}: " + \
    ", ".join(f"{x['strategy'][:6]} {x['coin']}" for x in n2 if not x["identical"])
print(json.dumps(res, indent=1))
