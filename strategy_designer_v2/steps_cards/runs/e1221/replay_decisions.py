"""E35's proof on the finished runs (session E, 2026-12-21): every run's loop journal (orchestration/loop/<run>/loop.jsonl)
replayed at each of its "no candidate left" stops, with the run's wishes as the index answers them today: the decision
the loop took (stop, or call the components step) against the decision of the rule with E35 (a fresh call of the loop:
asked_here False). A run whose decisions all agree is unchanged.

  VENV_PYTHON replay_decisions.py OUT.json
"""
import json, sys
from pathlib import Path

STEPS = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(STEPS / "orchestration/loop/helper"))
import loop  # noqa: E402

out, changed = {}, []
for f in sorted((STEPS / "orchestration/loop").glob("*_run/loop.jsonl")):
    run = f.parent.name
    lines = [json.loads(l) for l in f.read_text().splitlines() if l.strip()]
    open_now = bool(loop.wishes.open_wishes([run], STEPS))
    stops = []
    for i, t in enumerate(lines):
        if t.get("stop") != "no candidate left":
            continue
        before = lines[:i]
        n, last = 0, None
        for x in before:
            if "components" in x:
                n, last = 0, x
            elif "turn" in x:
                n += 1
        old = "call" if open_now and (n >= loop.COMPONENTS_EVERY or n > 0) else "stop"
        new = "call" if open_now and (n >= loop.COMPONENTS_EVERY or n > 0 or loop.unanswered(last)) else "stop"
        stops.append({"line": i, "turns_since": n, "last_call": (last or {}).get("outcome"), "open_wishes": open_now,
                      "old": old, "new": new})
        if old != new:
            changed.append((run, i))
    out[run] = stops
summary = {"runs": len(out), "no_candidate_stops": sum(map(len, out.values())), "decisions_changed": changed}
Path(sys.argv[1]).write_text(json.dumps({"summary": summary, "runs": out}, indent=1))
print(json.dumps(summary))
