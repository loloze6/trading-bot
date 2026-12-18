"""Proof of commit f047643c781 (a veto's transforms count in the regime detector's history length), record:
runs/NIGHT_20261218_DATA_MECHANISM_RUN.md. The commit changes one thing: the length of each detector component's
history (`lookback`, the deque's maxlen). Where the length is the same before and after, the engine runs the same.
For every config on disk (step 3's plans of every run, the portfolios' strategies), the detector's lookback is computed
with the engine before the commit (its file from git, passed as an argument) and after (this tree).

  VENV_PYTHON -I .../proof_veto_lookback.py ENGINE_BEFORE.py   -> proof_veto_lookback.json
Why this cannot leak: it builds engines from finished configs; no data is read, no decision reads it.
"""
import glob
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[4]
sys.path.insert(0, str(REPO / "trading-bot"))
from strategies.regime_engine import ConfigDrivenRegimeEngine as After  # noqa: E402

spec = importlib.util.spec_from_file_location("regime_engine_before", sys.argv[1])
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
Before = mod.ConfigDrivenRegimeEngine

files = sorted(set(glob.glob(str(REPO / "strategy_designer_v2/steps_cards/03_test_plan/**/*_config.json"), recursive=True))
               | set(glob.glob(str(REPO / "trading-bot/portfolios/**/*.json"), recursive=True)))
out = {"configs_read": 0, "with_a_detector": 0, "same_lookback": 0, "changed": [], "not_built": 0}
for f in files:
    try:
        c = json.loads(Path(f).read_text())
    except Exception:
        continue
    rd = c.get("regime_detector") if isinstance(c, dict) else None
    out["configs_read"] += 1
    if not rd or not rd.get("components"):
        continue
    out["with_a_detector"] += 1
    try:
        b, a = Before(rd).lookback, After(rd).lookback
    except Exception:
        out["not_built"] += 1
        continue
    if a == b:
        out["same_lookback"] += 1
    else:
        out["changed"].append({"config": str(Path(f).relative_to(REPO)), "before": b, "after": a})
(HERE / "proof_veto_lookback.json").write_text(json.dumps(out, indent=1) + "\n")
print(json.dumps({k: v for k, v in out.items() if k != "changed"}), len(out["changed"]))
for x in out["changed"]:
    print(x)
