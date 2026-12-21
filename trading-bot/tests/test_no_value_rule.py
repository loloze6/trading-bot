"""Topic 77 (the operator, 2026-12-20: "0 gives wrong decisions silently; no value gives no decision, visibly").

One rule: a value a decision reads that lacks its history (a transform with fewer values than it needs, a component
not ready) or has no value is no value (NaN), never 0. The strategy then makes no new decision on the bar (the bot
holds its position) and the bar is counted (metrics.json "nan_forecast"). The warm-up, before a strategy has ever
been ready, is unchanged.
"""
import math

import numpy as np
import pandas as pd

from strategies.regime_engine import ConfigDrivenRegimeEngine
from strategies.registry import apply_transform_pipeline
from strategies.strategy_base import MarketRegime, SubStrategyComponent


def nan(x):
    return isinstance(x, float) and math.isnan(x)


# ---- the transforms --------------------------------------------------------------------------------------------

def test_a_history_op_short_of_its_history_gives_no_value():
    h = pd.Series(np.arange(1.0, 30.0))                    # 29 values
    assert nan(apply_transform_pipeline(h, [{"op": "zscore"}]))             # needs 30
    assert nan(apply_transform_pipeline(h, [{"op": "percentile"}]))         # needs 50
    assert nan(apply_transform_pipeline(h, [{"op": "standardise", "params": {"window": 90, "min_periods": 29}}]))
    assert not nan(apply_transform_pipeline(pd.Series(np.arange(1.0, 31.0)), [{"op": "zscore"}]))
    assert not nan(apply_transform_pipeline(h, [{"op": "standardise", "params": {"window": 90, "min_periods": 28}}]))


def test_scalar_ops_need_one_value_and_an_empty_history_is_no_value():
    assert apply_transform_pipeline(pd.Series([2.0]), [{"op": "scale", "params": {"factor": 3.0}}]) == 6.0
    assert nan(apply_transform_pipeline(pd.Series([], dtype=float), [{"op": "scale", "params": {"factor": 3.0}}]))


# ---- the regime detector ---------------------------------------------------------------------------------------

class Feed(SubStrategyComponent):
    """Reads column `x` of the last row as it is (NaN included)."""

    def __init__(self, name="x", weight=1.0, parameters=None):
        super().__init__(name, weight, parameters or {})
        self._raw_value = 0.0
        self.data = None

    def update(self, data):
        self.data = data
        self._raw_value = float(data["x"].iloc[-1])

    def is_ready(self):
        return self.data is not None

    def generate_forecast(self):
        return None

    def get_required_periods(self):
        return 1


def _engine(vetoes=(), rules=(), extra=()):
    comps = [{"id": "a", "class": f"{__name__}.Feed"}] + list(extra)
    return ConfigDrivenRegimeEngine({"mode": "threshold_rules", "components": comps, "vetoes": list(vetoes),
                                     "rules": list(rules), "default_regime": "unknown"})


def _feed(eng, values):
    out = []
    for i in range(1, len(values) + 1):
        eng.update(pd.DataFrame({"x": values[:i], "close": [1.0] * i}))
        out.append(eng.classify())
    return out


def test_a_veto_with_no_value_makes_no_decision_and_keeps_the_regime():
    eng = _engine(vetoes=[{"id": "a", "transforms": [{"op": "identity"}], "rules": [{"op": "gt", "value": 5}],
                           "result": "chop"}])
    out = _feed(eng, [9.0, float("nan"), 1.0])
    assert out[0][0] == MarketRegime.CHOP and "no_value" not in out[0][1]
    assert out[1][0] == MarketRegime.CHOP and out[1][1]["no_value"] == "veto a"     # unknown: no decision
    assert out[2][0] == MarketRegime.UNKNOWN and "no_value" not in out[2][1]


def test_a_rule_reading_no_value_is_unknown_unless_another_condition_already_fails():
    rule = {"regime": "trending", "any_of": [[{"id": "a", "op": "gt", "value": 0}, {"id": "b", "op": "gt", "value": 0}]]}
    extra = [{"id": "b", "class": f"{__name__}.Feed"}]
    eng = _engine(rules=[rule], extra=extra)
    # a > 0 is true, b is no value: whether the rule matches is unknown -> no decision
    eng.update(pd.DataFrame({"x": [1.0]}))
    eng._history["b"].clear(); eng._history["b"].append(float("nan"))
    regime, dbg = eng.classify()
    assert dbg.get("no_value") == "a rule"
    # a > 0 is false: the set fails whatever b is -> a decision (the default regime)
    eng.update(pd.DataFrame({"x": [-1.0]}))
    eng._history["b"].clear(); eng._history["b"].append(float("nan"))
    regime, dbg = eng.classify()
    assert regime == MarketRegime.UNKNOWN and "no_value" not in dbg


def test_the_detector_waits_for_its_vetoes_history():
    veto = {"id": "a", "transforms": [{"op": "standardise", "params": {"window": 90, "min_periods": 22}}],
            "rules": [{"op": "lt", "value": 10}], "result": "chop"}
    eng = _engine(vetoes=[veto])
    assert eng.get_required_periods() == 1 + 22          # its first value at 1 bar, 22 more for min_periods
    for i in range(1, 24):
        eng.update(pd.DataFrame({"x": np.linspace(1, 2, i), "close": [1.0] * i}))
        assert eng.is_ready() == (i >= 23), i
    regime, dbg = eng.classify()
    assert "no_value" not in dbg


# ---- the strategy: warm-up unchanged, later not ready is no value -----------------------------------------------

def test_not_ready_after_being_ready_is_no_value_and_the_warm_up_is_unchanged():
    from strategies.strategy_base import MainStrategy

    class S(MainStrategy):
        def __init__(self):
            self.ready = False

        def is_ready(self):
            return self.ready

        def generate_forecast(self):
            return 5.0, None, MarketRegime.UNKNOWN, 1.0, {}

        def update(self, d): ...

    s = S()
    assert s.generate_signals().forecast == 0.0          # warm-up: never ready yet, unchanged
    s.ready = True
    assert s.generate_signals().forecast == 5.0
    s.ready = False                                      # e.g. a gap reset its history
    assert nan(s.generate_signals().forecast)            # no value: the bot holds and counts the bar
