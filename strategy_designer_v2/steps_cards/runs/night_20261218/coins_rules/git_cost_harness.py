"""Time the engine's git calls per window: run run_protocol.py in this process on one coin's windows, with
core.backtester._get_git_sha wrapped to time each call (mode 'real') or replaced by the same value computed once
(mode 'once'). Usage: python harness.py CONFIG PROTO_JSON OUT_DIR MODE"""
import json, runpy, sys, time
from pathlib import Path
BT = Path("/home/user/trading-bot/trading-bot/backtest")
sys.path.insert(0, str(BT)); sys.path.insert(0, str(BT.parent))
import core.backtester as cbt
config, proto, out, mode = sys.argv[1:5]
calls, orig = [], cbt._get_git_sha
if mode == "real":
    def timed():
        t = time.time(); v = orig(); calls.append(time.time() - t); return v
    cbt._get_git_sha = timed
else:
    once = orig()
    cbt._get_git_sha = lambda: once
t0 = time.time()
sys.argv = ["run_protocol.py", config, proto, "--out-dir", out, "--legacy-verdict-retired", "--trades-file-in-out-dir"]
import os; os.chdir(BT)
try:
    runpy.run_path(str(BT / "run_protocol.py"), run_name="__main__")
except SystemExit:
    pass
total = time.time() - t0
print("HARNESS " + json.dumps({"mode": mode, "total_s": round(total, 1), "windows": len(json.load(open(proto))["windows"]),
                               "git_calls": len(calls), "git_s": round(sum(calls), 1),
                               "git_each_s": [round(c, 1) for c in calls]}), flush=True)
