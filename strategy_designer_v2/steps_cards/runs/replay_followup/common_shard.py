"""REPLAY_FOLLOWUP part 3, one shard: the common record (orchestration/common_record/helper/common_record.py,
unchanged) of each key of common_keys.json (stable order) whose position p (0-based) has p % n == i - 1; a key whose
result exists is skipped. Each key leaves, in folders not git-ignored: the small files in the standard layout
(orchestration/common_record/replay_<run>/<id>.json and INDEX.md, 04_backtest/replay_<run>/common/backtests/<id>/
run.md, config.json, chart files and per-window summaries, 05_verification/replay_<run>/common/verdicts/<id>/,
06_profitability/replay_<run>/common/checks/<id>/), and the whole common record packed in
runs/replay_followup/common_records/<run>__<id>.tar.gz. Every step runs under VENV_PYTHON (the pinned venv): the helper
is started with it and passes it on.
  python3 runs/replay_followup/common_shard.py --shard i/n --python VENV_PYTHON [--keys FILE]
Why this cannot leak: step 4 unchanged (warm-up, holdout guard), the final coins never read (common_record)."""
import argparse, json, subprocess, tarfile, time
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
PACKS = HERE / "common_records"


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--shard", required=True)
    a.add_argument("--python", required=True)
    a.add_argument("--keys", default="common_keys.json", help="the list of keys, a file beside this script")
    args = a.parse_args()
    i, n = (int(x) for x in args.shard.split("/"))
    keys = json.loads((HERE / args.keys).read_text())
    PACKS.mkdir(exist_ok=True)
    for p, key in enumerate(keys):
        if p % n != i - 1:
            continue
        src, rid = key.split("__", 1)
        run = f"replay_{src}"
        res = STEPS / "orchestration/common_record" / run / f"{rid}.json"
        pack = PACKS / f"{key}.tar.gz"
        rec = STEPS / "04_backtest" / run / "common" / "backtests" / rid
        t0 = time.time()
        if not res.exists():
            r = subprocess.run([args.python, str(STEPS / "orchestration/common_record/helper/common_record.py"),
                                str(STEPS / "03_test_plan" / run / "plans" / f"{rid}.md"), "--run", run, "--python", args.python],
                               cwd=STEPS, capture_output=True, text=True)
            (PACKS / f"{key}.log").write_text((r.stdout + r.stderr)[-20000:])
            if not res.exists():
                print(f"{key}: FAILED (see common_records/{key}.log)", flush=True)
                continue
        if not pack.exists():
            with tarfile.open(pack, "w:gz") as tar:
                tar.add(rec, arcname=f"{run}/common/backtests/{rid}")
        print(f"{key}: done in {time.time() - t0:.0f} s", flush=True)


if __name__ == "__main__":
    main()
