"""Topic 81 (the operator, 2026-12-21, option A): a measure undefined on a real day because the activity it is measured
against was zero (a share of a day when nothing traded: 0/0; the log change of an open interest that was zero) gives no
value, as a missing input does (topic 77); the bot holds and counts that bar. The component says why
(debug_info["reason"] = ZERO_ACTIVITY); the real-data check allows a bar without a value only there (or where an input
is missing), and counts it.
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parent))
import component_harness as H  # noqa: E402
from strategies.strategy_base import ZERO_ACTIVITY  # noqa: E402


def _perp_days(n=30, idle=(10,)):
    d = pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=n, freq="D"), "open": 1.0, "high": 1.0,
                      "low": 1.0, "close": 1.0, "volume": 1.0,
                      "perp_buy_volume": 6.0, "perp_sell_volume": 4.0, "liquidation_volume": 1.0,
                      "open_interest": 100.0})
    for i in idle:                                   # a day the perpetual traded nothing, no position open
        d.loc[i, ["perp_buy_volume", "perp_sell_volume", "liquidation_volume", "open_interest"]] = 0.0
    return d


def test_a_share_of_a_day_with_no_trade_is_no_value_and_says_why():
    c = H.SC.PerpBuyShareComponent(parameters={"period": 1})
    d = _perp_days()
    c.update(d.iloc[:11])
    assert np.isnan(c.raw_value()) and c.debug_info["reason"] == ZERO_ACTIVITY
    c.update(d.iloc[:12])
    assert c.raw_value() == 0.6 - 0.5
    d.loc[10, "perp_sell_volume"] = np.nan           # a missing input keeps its own reason
    c.update(d.iloc[:11])
    assert np.isnan(c.raw_value()) and c.debug_info["reason"] != ZERO_ACTIVITY


def test_the_check_allows_a_zero_activity_day_and_counts_it():
    d = _perp_days()
    for cls, params, idle_bars in ((H.SC.PerpBuyShareComponent, {"period": 1}, 1),
                                   (H.SC.LiquidationShareComponent, {"period": 1}, 1),
                                   (H.SC.OpenInterestChangeComponent, {"period": 1}, 2)):   # day 10 now, day 11 then
        counts = {}
        assert H.check_real_data(cls, params, data={"X": d}, counts=counts) == [], cls.__name__
        assert counts["X"][2] == idle_bars and counts["X"][3] == 0, (cls.__name__, counts)


def test_a_missing_value_without_a_reason_still_fails():
    """A bar without a value whose inputs are all there and whose activity was not zero is still a failure."""
    class Odd(H.SC.PerpBuyShareComponent):
        def update(self, data):
            super().update(data)
            if len(data) == 20:
                self._raw_value, self.debug_info = float("nan"), {"reason": "something else"}
    fails = H.check_real_data(Odd, {"period": 1}, data={"X": _perp_days()})
    assert len(fails) == 1 and "1 of 30 bars without a finite value" in fails[0]
