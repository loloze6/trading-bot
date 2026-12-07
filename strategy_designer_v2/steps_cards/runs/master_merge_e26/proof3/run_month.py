"""Proof 3: the bot's backtest mode (live/portfolio_run.py, unchanged) on one month, in the tree it is started in
(cwd = that tree's trading-bot/). Same portfolio copy, same windows file, same exchange steps for both trees.
  VENV python run_month.py BARS OUT_ROOT RUN_NAME"""
import json, os, sys, logging
sys.path.insert(0, os.getcwd())
from pathlib import Path
from live.portfolio_run import run_backtest_mode
from utils.logger import setup_logger
S = Path("/tmp/claude-0/s/324548152971/scratchpad/proof3")
bars, root, name = sys.argv[1:4]
setup_logger("trading_bot", f"{root}/{name}.log", logging.WARNING, console=False)
steps = json.loads((S / "steps.json").read_text())
print(run_backtest_mode(str(S / "v8_14coins/portfolio.json"), name, bars, "windows", "w1", 10000.0, steps,
                        root=root, windows_file=S / "month.json", workers=int(sys.argv[4]) if len(sys.argv) > 4 else 2))
