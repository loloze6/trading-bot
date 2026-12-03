"""REPLAY_FOLLOWUP part 4 (a), the proof of the box reader on a fixed input: every one of v6's 133 candidates read by
boxes.read_book before the change (its regime computed from the coin's daily price file: BEFORE, a copy of the file
at this branch's base) and after (the record's columns, common/regime.md's contract, rule 3); every cell compared.
  python3 proof_boxes.py BEFORE_BOXES_PY
Why this cannot leak: finished records read after the fact."""
import importlib.util, json, math, sys
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import boxes as after  # noqa: E402
import update as up  # noqa: E402
before = type(sys)("boxes_before")                     # the earlier file, run as if it stood where boxes.py stands
before.__file__ = after.__file__
exec(compile(Path(sys.argv[1]).read_text(), after.__file__, "exec"), before.__dict__)
p6 = json.loads((up.PORTFOLIOS / "v6" / "portfolio.json").read_text())
rows = {r["key"]: r for r in json.loads((up.cb.REG / "books.json").read_text())}
same = diff = 0
for k in p6["candidates"]:
    rec = up.record_dir(rows[k])
    a, b = before.read_book(rec), after.read_book(rec)
    eq = a["boxes"] == b["boxes"] and a["days_held"] == b["days_held"] and all(
        all((x == y) or (isinstance(x, float) and isinstance(y, float) and math.isclose(x, y, rel_tol=0, abs_tol=0))
            for x, y in zip(a["cells"][c].values(), b["cells"][c].values())) for c in a["cells"]) and (
        a["return_in_boxes"] == b["return_in_boxes"])
    same += eq; diff += not eq
    if not eq:
        print("differs:", k, rows[k].get("bar"))
print(f"{same + diff} candidates read; {same} identical in every cell (presence, market, times the market, return, days), boxes and days held; {diff} differ")
