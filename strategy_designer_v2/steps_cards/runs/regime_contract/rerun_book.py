"""REGIME_CONTRACT proof, a regime named: one book of topics/57_review/regime_retest/element_check.json rerun by step 4
on this branch, with the new regime built into its stored plan and config (retest.py's new_config, unchanged, as
A18's rerun_books.py did), and step 3's declaration added to the plan's header (the line step 3 now writes). No model
call.

  python3 rerun_book.py KEY --python VENV_PYTHON --work DIR      (KEY: run/plan id, e.g. night7_chopreversal_run/035-01_..._1d)

WHY THIS CANNOT LEAK: step 4 is called unchanged (warm-up, holdout guard); the regime's components and the record's
columns read closes up to the bar's own close.
"""
import argparse, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
sys.path.insert(0, str(STEPS / "topics/57_review/regime_retest"))
sys.path.insert(0, str(STEPS / "common"))
import retest  # noqa: E402
import regime as R  # noqa: E402
from lib import with_header_field  # noqa: E402


def main():
    a = argparse.ArgumentParser()
    a.add_argument("key")
    a.add_argument("--python", required=True)
    a.add_argument("--work", type=Path, required=True)
    args = a.parse_args()
    run, rid = args.key.split("/", 1)
    plan0 = STEPS / "03_test_plan" / run / "plans" / f"{rid}.md"
    text = plan0.read_text()
    bar = next(l.split(":", 1)[1].strip() for l in text.splitlines() if l.startswith("data-bar:"))
    config, *_ = retest.new_config(json.loads(plan0.with_name(rid + "_config.json").read_text()), bar,
                                   "VolatilityMedianAgeComponent")
    plan = args.work / run / "plans" / f"{rid}.md"
    plan.parent.mkdir(parents=True, exist_ok=True)
    plan.write_text(with_header_field(text, R.METHOD_FIELD, R.method_text()))
    plan.with_name(rid + "_config.json").write_text(json.dumps(config, indent=1) + "\n")
    cmd = [STEPS / "04_backtest/helper/run_backtest.py", plan, "--python", args.python,
           "--out-root", args.work / run / "backtests"]
    p = subprocess.run([sys.executable] + [str(c) for c in cmd], capture_output=True, text=True)
    print(args.key, "rc", p.returncode, (p.stdout + p.stderr)[-300:], flush=True)


if __name__ == "__main__":
    main()
