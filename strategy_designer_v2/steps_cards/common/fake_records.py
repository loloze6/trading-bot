"""For the tests only: the completeness file of a hand-made record (common/completeness.py), as if every coin and window
in its rows had been asked and run. No price is named, so none is compared."""
import json
from pathlib import Path

import pandas as pd

import coins as co
import completeness as cp


def complete(record, bar="1d"):
    record = Path(record)
    b = pd.read_csv(record / "chart_bars.csv.gz", usecols=["coin", "window"]).drop_duplicates()
    done = {}
    for c, w in b.itertuples(index=False):
        done.setdefault(c, []).append(int(w[1:]))
    (record / cp.FILE).write_text(json.dumps({
        "state": "complete", "coins": {c: {"done": sorted(k), "impossible": {}, "missing": {}} for c, k in done.items()}, "bar": bar,
        "made_with": {"rule": cp.RULE, "price_series": co.PRICE_SERIES, "prices_to": "2100-01-01", "prices": {},
                      "config": ""}}))
