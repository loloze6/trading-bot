"""B24 proof (c): an idea's recorded category (common/idea_category.py) equals the census B21's (ideas.csv), idea by idea."""
import csv, json, sys
from pathlib import Path
CARDS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(CARDS / "common"))
import idea_category as IC
rows = list(csv.DictReader(open(CARDS / "topics/57_review/b21/ideas.csv")))
diff, missing = [], 0
for r in rows:
    cfg = CARDS / "03_test_plan" / r["run"] / "plans" / f"{r['idea']}_config.json"
    if not cfg.exists():
        missing += 1; continue
    c = IC.category(json.loads(cfg.read_text()), r["bar"])
    for k in ("information", "source_of_return", "compared_with", "horizon", "method", "signal_form"):
        if c[k] != r[k]:
            diff.append((r["run"], r["idea"], k, r[k], c[k]))
    if str(c["hold_hours"]) != r["hold_hours"]:
        diff.append((r["run"], r["idea"], "hold_hours", r["hold_hours"], c["hold_hours"]))
print(f"ideas in the census: {len(rows)}; config missing: {missing}; compared: {len(rows) - missing}; "
      f"differences: {len(diff)} (6 questions and the hold, {6 + 1} fields each)")
for d in diff[:20]:
    print(d)
