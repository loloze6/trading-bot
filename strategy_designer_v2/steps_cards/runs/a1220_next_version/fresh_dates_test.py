"""Proposal A (runs/A1220_NEXT_VERSION_RUN.md), READY, NOT RUN: the final test on fresh dates instead of fresh coins.
The versions named below, frozen as built, on the 25 portfolio coins (the common records' coins), on every complete
day after 2026-08-31 (the last day of the last research window, w32), by the forward record's own runner
(orchestration/forward_record/helper/forward_record.py, `update`), each version in its own folder under
orchestration/combine/final_tests/fresh_dates_2026-09-01/. Its expected outcomes are written in
fresh_dates_expected.md beside this script, before the first run. Run it only on the operator's go: once read, the
dates are no longer fresh.

  python3 runs/a1220_next_version/fresh_dates_test.py VERSION [VERSION ...] --python VENV_PYTHON [--name FOLDER]

2026-12-21, after its first run (runs/A1220_NEXT_VERSION_RUN.md, section 6): the engine's records go to
04_backtest/<FOLDER>/<version>/ (never forward_<version>); a rerun takes a new FOLDER; the forward record now ends the
window on the last day every file the version reads covers and refuses a strategy with no record.

Why this cannot leak: the versions are fixed before the run (their portfolio.json, frozen here); each bar's decision is
the engine's, on data up to that bar's close; only days after 2026-08-31 are counted; the sealed holdout (2027-01-01 to
2027-06-30, trading-bot/config/campaign_data_policy.yaml) is not reached.
"""
import argparse, json, sys
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "orchestration" / "forward_record" / "helper")); sys.path.insert(0, str(STEPS / "common"))
import forward_record as fr  # noqa: E402
from lib import write_atomic  # noqa: E402

START = "2026-08-31"          # the last day of w32 (04_backtest/windows/research_2016.json): the first fresh day is the next
OUT = STEPS / "orchestration" / "combine" / "final_tests" / "fresh_dates_2026-09-01"


def main():
    a = argparse.ArgumentParser(); a.add_argument("version", nargs="+"); a.add_argument("--python", required=True)
    a.add_argument("--name", default=OUT.name, help="the test's folder under final_tests/ (a new name for a rerun)")
    args = a.parse_args()
    out = OUT.parent / args.name
    if not (HERE / "fresh_dates_expected.md").exists():
        sys.exit("refused: the expected outcomes are written before the first run")
    for v in args.version:
        folder = out / v
        if not (folder / "frozen.json").exists():           # frozen once, with the fresh dates' start day
            frozen = fr.freeze(v)
            frozen.update({"start_day": START, "start_reason": "the day after the last research window (w32): dates no portfolio rule read"})
            folder.mkdir(parents=True, exist_ok=True)
            write_atomic(folder / "frozen.json", json.dumps(frozen, indent=1) + "\n")
        # its own engine folder (2026-12-21): never forward_<version>, the name of the version's real forward record
        print(v, fr.update(v, args.python, folder=folder, engine_root=STEPS / "04_backtest" / args.name / v))


if __name__ == "__main__":
    sys.path.insert(0, str(STEPS / "common")); import pinned; pinned.ensure()
    main()
