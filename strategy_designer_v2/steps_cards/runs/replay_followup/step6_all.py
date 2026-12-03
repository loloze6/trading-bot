"""REPLAY_FOLLOWUP part 1: the replay's 466 kept records, each given its regime columns by the contract's command
(04_backtest/helper/write_regime.py) and checked again by step 6, under the interpreter given (the project's pinned
venv: trading-bot/requirements.txt). The replay's own step 6 ran under the container's system Python (pandas 3.0.5).
  python3 step6_all.py --python VENV_PYTHON [--jobs 4]
Reads each pack from the data branches (origin/regime-replay-s1..s16), unpacks it in a temporary folder in the replay's
own layout (<base>/backtests/<id>, <base>/plans: run.md's plan link), writes the columns, runs step 6, keeps
`step6_pinned/<run>__<id>.json` (step 6's result.json) and deletes the folder. No engine call, no model call.
Why this cannot leak: the columns use closes up to each bar's close; step 6 reads finished records."""
import argparse, json, shutil, subprocess, sys, tarfile, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
REPO = STEPS.parents[1]
PACKS = "strategy_designer_v2/steps_cards/topics/57_review/regime_retest/replay_records"
OUT = HERE / "step6_pinned"


def blob(key):
    for i in range(1, 17):
        p = subprocess.run(["git", "show", f"origin/regime-replay-s{i}:{PACKS}/{key}.tar.gz"], cwd=REPO, capture_output=True)
        if p.returncode == 0:
            return p.stdout
    raise FileNotFoundError(key)


def one(key, python):
    out = OUT / f"{key}.json"
    if out.exists():
        return key, "kept"
    run, rid = key.split("__", 1)
    with tempfile.TemporaryDirectory(dir="/home/user/work") as tmp:
        t = Path(tmp)
        (t / "pack.tar.gz").write_bytes(blob(key))
        with tarfile.open(t / "pack.tar.gz") as tar:
            tar.extractall(t / "x", filter="data")
        base = t / "b"
        (base / "backtests").mkdir(parents=True)
        shutil.move(t / "x" / run / rid, base / "backtests" / rid)
        shutil.move(t / "x" / run / "plans", base / "plans")
        rec = base / "backtests" / rid
        for cmd in ([STEPS / "04_backtest/helper/write_regime.py", rec],
                    [STEPS / "06_profitability/helper/check_profitability.py", rec, "--checks-dir", base / "checks"]):
            p = subprocess.run([python] + [str(c) for c in cmd], capture_output=True, text=True)
            if p.returncode:
                return key, "FAILED " + (p.stdout + p.stderr)[-300:]
        res = base / "checks" / rid / "result.json"
        out.write_text(res.read_text())
        return key, json.loads(res.read_text())["status"]


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--python", required=True)
    a.add_argument("--jobs", type=int, default=4)
    args = a.parse_args()
    OUT.mkdir(exist_ok=True)
    keys = sorted(f.stem for f in (STEPS / "topics/57_review/regime_retest/replay").glob("*.json"))
    with ThreadPoolExecutor(args.jobs) as ex:
        for k, s in ex.map(lambda k: one(k, args.python), keys):
            print(f"{k}: {s}", flush=True)


if __name__ == "__main__":
    main()
