"""The bot's own P1 'engine' check (live/proof/portfolio_proof.py p1_engine, unchanged) on a proof-3 run, in the
tree it is started in: every instance's record.csv against the backtest engine's per-bar record, byte for byte.
The run's one window is read from the proof's windows file (the tool reads the research's by default).
  VENV python engine_p1.py RUN_DIR OUT.json"""
import json, os, sys
sys.path.insert(0, os.getcwd())
from pathlib import Path
import live.portfolio_run as pr
orig = pr.research_windows
pr.research_windows = lambda spec, path=None: orig(spec, Path("/tmp/claude-0/s/324548152971/scratchpad/proof3/month.json"))
from live.proof import portfolio_proof as pp
run_dir = Path(sys.argv[1])
res = pp.p1_engine(run_dir, json.loads((run_dir / "portfolio.json").read_text()), workers=3)
json.dump(res, open(sys.argv[2], "w"), indent=0)
bad = [r for r in res if not r["identical"]]
print(len(res), "instances,", len(res) - len(bad), "identical;", sorted({r["strategy"][:12] for r in bad}))
