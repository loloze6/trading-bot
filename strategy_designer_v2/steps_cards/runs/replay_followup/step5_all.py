"""REPLAY_FOLLOWUP part 2: a fresh step 5 (one model call per idea: 05_verification/helper/make_verdict.py, its default
model, unchanged) on each listed idea's record in the store (replay_<run>). The ideas of one run run one after another
(the step's INDEX.md is written by each call); runs in parallel. Stops starting new calls once the calls' cost passes
the budget the designer set (30 USD).
  python3 step5_all.py KEYS_FILE --python VENV_PYTHON [--jobs 4] [--stop-at 30]
KEYS_FILE: one `<run>__<id>` per line. Logs: replay_followup/step5_logs/<run>__<id>.txt (the step's own output, its
cost lines included)."""
import argparse, re, subprocess, sys, threading
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
HERE = Path(__file__).resolve().parent
STEPS = HERE.parents[1]
LOGS = HERE / "step5_logs"
spent, lock = [0.0], threading.Lock()


def cost(text):
    return sum(float(x) for x in re.findall(r"model call: [^\n]*?; ([0-9.]+) USD", text))


def run_group(keys, python, stop):
    for key in keys:
        log = LOGS / f"{key}.txt"
        if log.exists():
            with lock:
                spent[0] += cost(log.read_text())
            continue
        with lock:
            if spent[0] > stop:
                print(f"{key}: not started (spent {spent[0]:.2f} USD)", flush=True)
                continue
        run, rid = key.split("__", 1)
        new = f"replay_{run}"
        p = subprocess.run([python, str(STEPS / "05_verification/helper/make_verdict.py"),
                            str(STEPS / "03_test_plan" / new / "plans" / f"{rid}.md"), "--python", python,
                            "--records-root", str(STEPS / "04_backtest" / new / "backtests"),
                            "--verdicts-dir", str(STEPS / "05_verification" / new / "verdicts")], capture_output=True, text=True)
        out = p.stdout + p.stderr
        log.write_text(out)
        with lock:
            spent[0] += cost(out)
            print(f"{key}: exit {p.returncode}; {out.strip().splitlines()[-1] if out.strip() else ''} | total {spent[0]:.2f} USD", flush=True)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("keys", type=Path)
    a.add_argument("--python", required=True)
    a.add_argument("--jobs", type=int, default=4)
    a.add_argument("--stop-at", type=float, default=30.0)
    args = a.parse_args()
    LOGS.mkdir(exist_ok=True)
    groups = {}
    for k in args.keys.read_text().split():
        groups.setdefault(k.split("__")[0], []).append(k)
    with ThreadPoolExecutor(args.jobs) as ex:
        list(ex.map(lambda g: run_group(g, args.python, args.stop_at), sorted(groups.values(), key=len, reverse=True)))
    print(f"spent {spent[0]:.4f} USD")


if __name__ == "__main__":
    main()
