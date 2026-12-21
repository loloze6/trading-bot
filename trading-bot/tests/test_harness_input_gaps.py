"""The harness's real-data check and a feed with gaps (2026-12-21, the funding run's 4 failed builds).

Topic 77: a measure whose input is missing gives no value. The check "once warm, a value on every bar" contradicted it
on coins whose feed files have gaps (OCEANUSD, STORJUSD's funding). One rule now: once warm, a value on every bar
where every input the component reads has a value; a bar with an input missing may have none, and is counted. Nothing
else is loosened.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import component_harness as H  # noqa: E402
from strategies.strategy_base import SubStrategyComponent  # noqa: E402


def _bars(n=60, gap=(20, 24)):
    d = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=n, freq="D"),
                      "open": 1.0, "high": 1.0, "low": 1.0, "close": np.linspace(1, 2, n), "volume": 1.0,
                      "funding_rate": np.linspace(1e-4, 2e-4, n)})
    d.loc[gap[0]:gap[1] - 1, "funding_rate"] = np.nan          # four days without funding
    return d


def test_a_feed_gap_is_counted_not_failed():
    cls = H.SC.FundingRateComponent
    counts = {}
    assert H.check_real_data(cls, {"period": 7}, data={"X": _bars()}, counts=counts) == []
    n, missing, idle, bad = counts["X"]
    assert (n, idle, bad) == (60 - 7 + 1, 0, 0)
    assert missing == 4 + 7 - 1                                # the 4 empty days and the 6 bars whose 7 rows reach one
    # the rows a component reads are taken as its warm-up length (an upper bound): period 1 warms up on 2 rows
    req = cls(parameters={"period": 1}).get_required_periods()
    assert H.check_real_data(cls, {"period": 1}, data={"X": _bars()}, counts=counts) == []
    assert counts["X"][1] == 4 + req - 1


class _HolesAnyway(SubStrategyComponent):
    """Reads the funding rate but gives no value on bar 40, whose inputs are all there: a defect the check must catch."""
    consumes_feeds = ("funding_rate",)

    def __init__(self, name="h", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self._raw_value = 0.0

    def update(self, data):
        self.data = data
        self._raw_value = float("nan") if len(data) == 41 else float(data["funding_rate"].iloc[-1])

    def is_ready(self):
        return self.data is not None

    def generate_forecast(self):
        return None

    def get_required_periods(self):
        return 1


def test_a_missing_value_where_every_input_is_there_still_fails():
    fails = H.check_real_data(_HolesAnyway, {}, data={"X": _bars()})
    assert len(fails) == 1 and "1 of 60 bars without a finite value once warm, every input there" in fails[0]


def test_a_component_reading_no_feed_counts_no_input_missing():
    d = _bars().drop(columns="funding_rate")
    counts = {}
    assert H.check_real_data(H.SC.VolumeRatioComponent, {"period": 10}, data={"X": d}, counts=counts) == []
    assert counts["X"][1] == 0 and counts["X"][0] == 60 - H.SC.VolumeRatioComponent(
        parameters={"period": 10}).get_required_periods() + 1
