"""Proof (RULE5_BOX_OF_THE_DAY_RUN.md): v8 rebuilt by update.build with rule 5's default form, from v8's own candidates,
into a scratch folder, compared file by file with the committed v8. Allowed differences, named: portfolio.json's
`made_utc` and `commit` (the time and commit of the rebuild); measures.json's `final_test` (added later by step 12).
  VENV_PYTHON runs/rule5_box_of_the_day/proof_v8.py SCRATCH_DIR
Ran on commit 069bc3188bc (branch rule5-box-of-the-day), which held the option `combine.RULE5_BOX_OF_THE_DAY`; the option
was removed after the operator's decision (2026-12-03), so this script runs only from a checkout of that commit.
"""
import filecmp, json, sys
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "orchestration/combine/helper"))
import update as up, combine as cb  # noqa: E402
out = Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
V8 = STEPS / "orchestration/combine/portfolios/v8"
up.PORTFOLIOS = out
rows = {r["key"]: r for r in json.loads((cb.REG / "books.json").read_text())}
keys = json.loads((V8 / "portfolio.json").read_text())["candidates"]
up.build("v8", keys, rows)                      # the default: rule5 = combine.RULE5_FIXED
new = out / "v8"
print("boxes.csv byte for byte:", filecmp.cmp(V8 / "boxes.csv", new / "boxes.csv", shallow=False))
a, b = (json.loads((d / "portfolio.json").read_text()) for d in (V8, new))
print("portfolio.json differs only in:", sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k)))
a, b = (json.loads((d / "measures.json").read_text()) for d in (V8, new))
print("measures.json differs only in:", sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k)))
a.pop("final_test", None) if False else None
strip = lambda t: "\n".join(l for l in t.splitlines())
ma = json.loads((V8 / "measures.json").read_text()); ma.pop("final_test", None)
print("measures.json without final_test, byte for byte as the helper writes it:",
      json.dumps(ma, indent=1) == (new / "measures.json").read_text())
