"""The proof's expected outcomes, read by rule on a result (validation/reading.md). The tool ignores a
specification's `expected` (the outcomes are the plan's, common/comparison.md); the proof's specifications keep the
outcomes written before they ran, and this reads them.

    VENV_PYTHON validation/check_expected.py specs/P1_market_regime.json proof/P1_market_regime.json
"""
import json, sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "helper"))
sys.path.insert(0, str(Path(__file__).resolve().parents[3] / "common"))
import compare as C  # noqa: E402

if __name__ == "__main__":
    import pinned
    pinned.ensure()
    spec, result = (json.loads(Path(a).read_text()) for a in sys.argv[1:3])
    for o in C.read_expected(spec.get("expected", []), result["tables"]):
        print(o["met"], "|", o["outcome"])
        for c in o["conditions"]:
            print("   ", c["met"], c["where"], c["column"], c["op"], c["value"], "actual:", c["actual"])
