"""The joined-price records of v28 and v8 on the live coins, made again in this container (they are git-ignored), by
test 3's own runner (`live_preparation/coin_choice/helper/backtest.py`): 4 pairs at a time, resumable.
  PRICE_SERIES=joined VENV_PYTHON runs/study_1m/make_records.py [WORKERS]
Why this can't leak: it reruns finished plans, unchanged, on the 32 research windows (to 2026-08-31)."""
import json, shutil, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]
for p in ("orchestration/path_to_live/helper", "orchestration/common_record/helper", "../../live_preparation/coin_choice/helper"):
    sys.path.insert(0, str(STEPS / p))
import path_to_live as p, tradable as tr, backtest as bt, common_record as cr  # noqa

windows = json.loads(cr.WINDOWS.read_text())
jobs, seen = [], set()
for v in ("v28", "v8"):
    w, rows = bt.version_books(v)
    for k in w:
        if k in seen: continue
        seen.add(k); r = rows[k]; plan = cr.find_plan(r["run"], r["id"])[0]
        bar = cr.header_fields(plan.read_text())["data-bar"]
        for c in tr.live_coins():
            c = c[:-3]
            if not bt.has_record(r, c):
                jobs.append(({"1d": 0, "4h": 1, "1h": 2}[bar], v == "v8", k, c, r, plan))
jobs.sort(key=lambda j: j[:4])
t0, done = time.time(), [0]

def one(j):
    bar, _, k, c, r, plan = j
    dest = bt.RECORDS / r["run"] / r["id"] / c
    if dest.exists(): shutil.rmtree(dest)
    t = time.time()
    try:
        cr.backtest(plan, sys.executable, dest, windows, [c])
        subprocess.run([sys.executable, str(STEPS / "04_backtest/helper/chart_files.py"), str(dest)], check=True, capture_output=True)
        s = "ok"
    except Exception as e:
        s = f"FAILED {type(e).__name__} {str(e)[:200]}"
    done[0] += 1
    print(f"{done[0]}/{len(jobs)} bar{bar} {time.time()-t:.0f}s total {(time.time()-t0)/60:.1f}min {c} {k[:50]} {s}", flush=True)

with ThreadPoolExecutor(int(sys.argv[1]) if len(sys.argv) > 1 else 4) as ex:
    list(ex.map(one, jobs))
