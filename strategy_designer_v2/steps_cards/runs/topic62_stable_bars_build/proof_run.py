"""Topic 62 build, the proof (2026-12-04): one plan's common record (step 4 on the 25 portfolio coins over the 32
research windows), made by the common_record helper of the code tree this script sits in (or of --tree), into DEST.
Run once from the code before the build (a worktree of the base commit) and once from the build; compare with
compare.py. Nothing is written in the steps' folders: DEST is a scratch folder.
Why this cannot leak: no rule changes how a bar is read; each window is its own run_backtest call with its own
dates, warm-up and holdout guard (the common record's own path); no final coin is read (portfolio_group()).
Run: VENV_PYTHON proof_run.py --tree TREE PLAN_MD DEST"""
import argparse, json, sys, time
from pathlib import Path

a = argparse.ArgumentParser()
a.add_argument("--tree", type=Path, required=True, help="the repository root whose code makes the record")
a.add_argument("plan", type=Path, help="03_test_plan/<run>/plans/<id>.md, relative to steps_cards/")
a.add_argument("dest", type=Path)
args = a.parse_args()
steps = args.tree.resolve() / "strategy_designer_v2" / "steps_cards"
sys.path.insert(0, str(steps / "orchestration" / "common_record" / "helper"))
import common_record as C  # noqa: E402  (the tree's own helper, its own coins.py and trading-bot)

windows = json.loads(C.WINDOWS.read_text(encoding="utf-8"))
t = time.time()
line = C.backtest(steps / args.plan, sys.executable, args.dest.resolve(), windows, C.coins.portfolio_group())
print(json.dumps({"plan": str(args.plan), "tree": str(args.tree), "seconds": round(time.time() - t),
                  "line": line}))
