"""Proof of topic 81's rule (record: runs/C1221_UNDEFINED_DAY_RUN.md): the real-data check on every built component
that reads a feed file (tests/built_components/<Class>.py, each of its settings, daily bars, every cached coin), with the
bars allowed for zero activity counted; for the components whose measure divides by an activity, those bars are
recounted independently from the data (the rows each bar reads: the activity summed over them is zero, or for the
open interest change a zero level on either day), and the two counts must be equal bar for bar. The other components'
result is compared with the check before this change (runs/c1221_harness_gaps/real_data_before_after.json).

  VENV_PYTHON -I .../real_data_zero_activity.py [CLASS ...]   -> real_data_zero_activity.json
(with CLASS names: only those classes are rerun, their rows replaced in the existing json)
Why this cannot leak: it runs the standard checks on stored files; no decision reads it.
"""
import json
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
TESTS = HERE.parents[3] / "trading-bot" / "tests"
sys.path.insert(0, str(TESTS.parent))
sys.path.insert(0, str(TESTS))
import component_harness as H  # noqa: E402
from strategies.strategy_base import ZERO_ACTIVITY  # noqa: E402

PRIOR = {(r["class"], json.dumps(r["settings"], sort_keys=True)): r
         for r in json.loads((HERE.parent / "c1221_harness_gaps" / "real_data_before_after.json").read_text())}


def zero_days(name, params, d, req):
    """Bars once warm (from row req - 1) whose read rows have every input and a zero activity, from the data alone."""
    p = int(H.SC.__dict__[name](parameters=dict(params)).period)      # the component's own period (its default)
    if name == "OpenInterestChangeComponent":
        oi = d["open_interest"].to_numpy(dtype=float)
        now, then = oi[req - 1:], oi[req - 1 - p:len(oi) - p]
        return ~np.isnan(now) & ~np.isnan(then) & ((now <= 0) | (then <= 0))
    if name == "TakerBuyShareComponent":
        a, b = d["taker_total_volume"], d["taker_buy_volume"]
        act, inputs = a, a.notna() & b.notna()
    else:
        cols = list(H.SC.__dict__[name].consumes_feeds)
        act = d["perp_buy_volume"] + d["perp_sell_volume"]
        inputs = d[cols].notna().all(axis=1)
    s = act.rolling(p).sum().to_numpy()[req - 1:]
    ok = inputs.astype(int).rolling(p).min().to_numpy()[req - 1:] == 1
    return ok & (s <= 0)


DIVIDES = {"PerpBuyShareComponent", "LiquidationShareComponent", "OpenInterestChangeComponent", "TakerBuyShareComponent"}
ONLY = set(sys.argv[1:])
OUT = HERE / "real_data_zero_activity.json"
rows = [r for r in json.loads(OUT.read_text()) if r["class"] not in ONLY] if ONLY and OUT.exists() else []
for f in sorted((TESTS / "built_components").glob("*.py")):
    s = H.load_spec(f)
    if ONLY and s.CLASS not in ONLY:
        continue
    cls = getattr(H.SC, s.CLASS, None)
    feeds = [x for x in getattr(cls, "consumes_feeds", ()) if x != "other_coins"] if cls else []
    if not feeds:
        continue
    data = H.real_data(feeds=cls.consumes_feeds)
    for p in H.distinct_settings(cls, s.SETTINGS):
        counts = {}
        fails = H.check_real_data(cls, p, data=data, counts=counts)
        row = {"class": s.CLASS, "settings": p, "bars": sum(c[0] for c in counts.values()),
               "input_missing": sum(c[1] for c in counts.values()), "zero_activity": sum(c[2] for c in counts.values()),
               "fail_after": len(fails), "coins_zero_activity": {k: c[2] for k, c in counts.items() if c[2]}}
        prior = PRIOR.get((s.CLASS, json.dumps(p, sort_keys=True)))
        row["fail_before"] = prior["fail_after"] if prior else None
        row["bars_before"] = prior["bars"] if prior else None
        if s.CLASS in DIVIDES:
            req = max(cls(parameters=dict(p)).get_required_periods(), 1)
            mism = {}
            for coin, d in data.items():
                why = []
                v = H.values_on(cls, p, d, reasons=why)
                flagged = ~np.isfinite(v) & np.array([r == ZERO_ACTIVITY for r in why], dtype=bool)
                expect = zero_days(s.CLASS, p, d, req)
                if len(expect) != len(flagged) or (expect != flagged).any():
                    mism[coin] = int((expect != flagged).sum()) if len(expect) == len(flagged) else "length"
            row["zero_activity_days_in_the_data"] = "equal on every coin" if not mism else mism
        rows.append(row)
        print(row["class"], p, row["bars"], row["input_missing"], row["zero_activity"], row["fail_before"], "->",
              row["fail_after"], row.get("zero_activity_days_in_the_data", ""), flush=True)
OUT.write_text(json.dumps(sorted(rows, key=lambda r: (r["class"], json.dumps(r["settings"], sort_keys=True))), indent=1) + "\n")
