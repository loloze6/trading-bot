"""Task 3 (ii) of session E: every named run's open wishes (components/helper/wishes.py, open_wishes), written to a
JSON file, so the open wishes before and after a change of the rule can be compared run by run.

  VENV_PYTHON open_wishes_all_runs.py STEPS_DIR OUT.json
Reads files only."""
import json, sys
from pathlib import Path

steps = Path(sys.argv[1]).resolve()
sys.path.insert(0, str(steps / "components" / "helper"))
import wishes  # noqa: E402

runs = sorted({p.parent.parent.name for p in steps.glob("03_test_plan/*_run/plans/COMPONENT_WISHLIST.md")})
out = {r: sorted(map(list, (w[:3] for w in wishes.open_wishes([r], steps)))) for r in runs}
Path(sys.argv[2]).write_text(json.dumps(out, indent=0))
print(len(runs), "runs with a wish list;", sum(map(len, out.values())), "open wishes")
