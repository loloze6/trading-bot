"""OLD_STATE_MARK (operator, 2026-12-02): one header line in each plan made under the old state, the 479 of
`topics/57_review/regime_retest/order.json` (every past idea naming a regime, made before 2026-11-30):
`regime-method: old-state (...)` (common/regime.md, "A plan made under the old state"), put before the header's
closing `---`. Idempotent: a plan already declaring a method is left as it is. Nothing else is touched.
  python3 runs/old_state_mark/mark.py
Why this cannot leak: it writes a label in plan files; no data is read."""
import json, re, sys
from pathlib import Path
STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "common"))
import regime as R  # noqa: E402

order = json.loads((STEPS / "topics/57_review/regime_retest/order.json").read_text())
done = kept = 0
for o in order:
    run, idea = o["key"].split("/")
    p = STEPS / "03_test_plan" / run / "plans" / f"{idea}.md"
    t = p.read_text()
    head, sep, body = t[3:].partition("\n---\n")
    if not t.startswith("---") or not sep:
        sys.exit(f"no header: {p}")
    if re.search(rf"^{R.METHOD_FIELD}:", head, re.M):
        kept += 1
        continue
    p.write_text("---" + head + f"\n{R.METHOD_FIELD}: {R.OLD_STATE_LINE}" + sep + body)
    done += 1
print(f"plans marked: {done}; already declaring a method: {kept}; of {len(order)}")
