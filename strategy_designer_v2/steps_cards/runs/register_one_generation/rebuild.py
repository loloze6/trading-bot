"""REGISTER_ONE_GENERATION: the register rebuilt under the rule "a result of the regime in force" (common/regime.md).
The helper's own functions, in `--all`'s order, with the replay's books added first by the standard call (`add`):
  1. leave_by_rule (the books that are not books of the register now leave, with their comparison and returns);
  2. add each confirmed record of 05_verification/replay_* (no comparison yet), as run_idea would;
  3. fill_sides, every book's comparison, the summaries (as `--all`).
One difference from `--all`: a book whose returns cannot be built on this machine (no bars, no chart file, no committed
returns) is listed and skipped, its comparison file kept as it was (`--all` stops at the first). Run with the venv:
  VENV_PYTHON runs/register_one_generation/rebuild.py
Why this cannot leak: it reads finished records after the fact; it changes no decision of any step."""
import json, sys, time
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "orchestration" / "ideas_similarities_check" / "helper"))
import ideas_similarities_check as isc  # noqa: E402

t0 = time.time()
gone = isc.leave_by_rule()
print(f"left: {len(gone)}", flush=True)
added = []
for v in sorted(STEPS.glob("05_verification/replay_*/verdicts/*/result.json")):
    run, rid = v.parts[-4], v.parts[-2]
    if isc.kind_of(run, rid) is None:
        continue
    row = isc.add(STEPS / "04_backtest" / run / "backtests" / rid, run)
    if row:
        added.append(row["key"])
print(f"added: {len(added)}", flush=True)
isc.fill_sides()
skipped = []
for i, r in enumerate(isc.books()):
    try:
        isc.write_comparison(r["key"])
    except FileNotFoundError as e:
        skipped.append(r["key"])
    if i % 50 == 0:
        print(f"{i} compared, {time.time() - t0:.0f} s", flush=True)
isc.write_summary()
out = {"left": gone, "added": added, "not_compared_here": skipped, "seconds": round(time.time() - t0)}
(Path(__file__).parent / "rebuild.json").write_text(json.dumps(out, indent=1) + "\n")
print(f"done: {len(gone)} left, {len(added)} added, {len(skipped)} not compared here, {out['seconds']} s")
