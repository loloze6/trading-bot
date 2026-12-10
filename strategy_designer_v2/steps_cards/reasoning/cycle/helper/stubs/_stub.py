"""The proof's stubs (reasoning/cycle/card.md): tiny stand-ins for the reasoning steps. Each writes a fixture file in
its contract's shape (reasoning/README.md), its cost from the fixture, and appends one line to the root's calls.log.
The fixture is REASONING_ROOT/fixture.json:
  {"cost": USD per call, "diagnosis": [hypotheses], "plans": {test: plan}, "readings": {test: reading},
   "challenges": {test: challenge}, "judge": {test: "helps" | "does not help"}, "fail": [step names]}
Missing entries take defaults: the plan's kind is the hypothesis's test_kind, the verdict "supported", the decision "keep".
No model call, no data read."""
import json, os, sys
from pathlib import Path

ROOT = Path(os.environ["REASONING_ROOT"])
FIX = json.loads((ROOT / "fixture.json").read_text())
COST = FIX.get("cost", 0.0)


def arg(name):
    a = sys.argv[1:]
    return a[a.index(name) + 1] if name in a else None


def log(step, what):
    with open(ROOT / "calls.log", "a") as fh:
        fh.write(f"{step} {what}\n")
    if step in FIX.get("fail", []):
        sys.exit(f"{step}: a stub told to fail")


def put(path, obj):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, indent=2) + "\n")


def hypothesis(campaign, test):
    """The hypothesis a test id names (H001.2 -> H001), from the diagnosis's or the reader's folder."""
    h = test.split(".")[0]
    for folder in ("diagnosis", "read_test"):
        f = ROOT / folder / f"{campaign}_run" / "hypotheses" / f"{h}.json"
        if f.exists():
            return json.loads(f.read_text())
    sys.exit(f"no hypothesis {h}")
