"""REPLAY_FOLLOWUP part 1: step 6 read from the record's regime columns against the replay's stored step 6 (computed
then in memory by step 4's own calculation), value by value.
  python3 compare_step6.py
Prints the count identical and every difference."""
import json, math
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]
REPLAY = STEPS / "topics/57_review/regime_retest/replay"


def flat(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items():
            yield from flat(v, f"{p}.{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from flat(v, f"{p}[{(v.get('measure') if isinstance(v, dict) else i)}]")
    else:
        yield p, x


same, diff = 0, []
for f in sorted((STEPS / "06_profitability").glob("replay_*/checks/*/result.json")):
    run, rid = f.parts[-4][len("replay_"):], f.parts[-2]
    old = json.loads((REPLAY / f"{run}__{rid}.json").read_text())["step6_result"]
    a, b = dict(flat(old)), dict(flat(json.loads(f.read_text())))
    d = [(k, a.get(k), b.get(k)) for k in sorted(set(a) | set(b))
         if not (a.get(k) == b.get(k) or (isinstance(a.get(k), float) and isinstance(b.get(k), float) and math.isclose(a[k], b[k], rel_tol=0, abs_tol=0)))]
    if d:
        diff.append((f"{run}/{rid}", d))
    else:
        same += 1
print(f"{same + len(diff)} compared; {same} identical in every value; {len(diff)} differ")
for k, d in diff:
    print(k)
    for x in d:
        print("   ", x)
