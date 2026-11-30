"""A18's proof, a regime named: the 15 books of topics/57_review/regime_retest/element_check.json (falling agitated),
rerun by step 4 with the new regime built into their stored plan and config (retest.py's new_config, unchanged), on
the merged tree. Step 6 is then read on each record before and after the A18 change (read_books.py). No model call.

  python3 rerun_books.py --shard i/n --python VENV_PYTHON --work DIR

WHY THIS CANNOT LEAK: step 4 is called unchanged (warm-up, holdout guard); the regime components read closes up to
the bar's own close.
"""
import argparse, json, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
RT = STEPS / "topics/57_review/regime_retest"
sys.path.insert(0, str(RT))
import retest  # noqa: E402


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--shard", default="1/1")
    a.add_argument("--python", required=True)
    a.add_argument("--work", type=Path, required=True)
    args = a.parse_args()
    i, n = (int(x) for x in args.shard.split("/"))
    for row in json.loads((RT / "element_check.json").read_text())[i - 1::n]:
        run, rid = row["key"].split("/", 1)
        plan0 = STEPS / "03_test_plan" / run / "plans" / f"{rid}.md"
        text = plan0.read_text()
        bar = next(l.split(":", 1)[1].strip() for l in text.splitlines() if l.startswith("data-bar:"))
        config, *_ = retest.new_config(json.loads(plan0.with_name(rid + "_config.json").read_text()), bar,
                                       "VolatilityMedianAgeComponent")
        base = args.work / run
        plan = base / "plans" / f"{rid}.md"
        plan.parent.mkdir(parents=True, exist_ok=True)
        plan.write_text(text)
        plan.with_name(rid + "_config.json").write_text(json.dumps(config, indent=1) + "\n")
        if (base / "backtests" / rid / "run.md").exists():
            continue
        du = STEPS / "orchestration" / "loop" / run / "data_use.json"
        cmd = [STEPS / "04_backtest/helper/run_backtest.py", plan, "--python", args.python, "--out-root", base / "backtests"] \
            + (["--data-use", du] if (retest.load(du) or {}).get("version") == 2 else [])
        p = subprocess.run([sys.executable] + [str(c) for c in cmd], capture_output=True, text=True)
        print(row["key"], "rc", p.returncode, (p.stdout + p.stderr)[-200:].replace("\n", " "), flush=True)


if __name__ == "__main__":
    main()
