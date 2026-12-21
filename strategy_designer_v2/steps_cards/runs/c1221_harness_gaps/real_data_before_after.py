"""Proof of the harness rule (record: runs/C1221_HARNESS_GAPS_RUN.md): the real-data check, before and after, on every
built component that reads a feed stored in a file (tests/built_components/<Class>.py, each of its settings), daily bars,
every cached coin. Before: the harness from git (HEAD before the change, passed as a file). After: this tree's. For each
(class, settings, coin): bars checked, bars with an input missing (after only), failures before and after.
A component reading no feed file has no bar with an input missing by construction (real_data_bars), so it is not rerun.

  VENV_PYTHON -I .../real_data_before_after.py OLD_HARNESS.py   -> real_data_before_after.json
Why this cannot leak: it runs the standard checks on stored files; no decision reads it.
"""
import importlib.util
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
TESTS = HERE.parents[3] / "trading-bot" / "tests"
sys.path.insert(0, str(TESTS.parent))
sys.path.insert(0, str(TESTS))
import component_harness as H  # noqa: E402

spec = importlib.util.spec_from_file_location("old_harness", sys.argv[1])
OLD = importlib.util.module_from_spec(spec)
spec.loader.exec_module(OLD)

rows = []
for f in sorted((TESTS / "built_components").glob("*.py")):
    s = H.load_spec(f)
    cls = getattr(H.SC, s.CLASS, None)
    feeds = [x for x in getattr(cls, "consumes_feeds", ()) if x != "other_coins"] if cls else []
    if not feeds:
        continue
    data = H.real_data(feeds=cls.consumes_feeds)
    for p in H.distinct_settings(cls, s.SETTINGS):
        old = OLD.check_real_data(cls, p, data=data)
        counts = {}
        new = H.check_real_data(cls, p, data=data, counts=counts)
        rows.append({"class": s.CLASS, "settings": p, "feeds": feeds, "coins": len(counts),
                     "bars": sum(c[0] for c in counts.values()), "input_missing": sum(c[1] for c in counts.values()),
                     "fail_before": len(old), "fail_after": len(new),
                     "coins_with_gaps": sorted(k for k, c in counts.items() if c[1]),
                     "failed_coins_before": sorted(x.split(": ")[1] for x in old)})
        print(rows[-1]["class"], p, rows[-1]["bars"], rows[-1]["input_missing"], len(old), len(new), flush=True)
(HERE / "real_data_before_after.json").write_text(json.dumps(rows, indent=1) + "\n")
