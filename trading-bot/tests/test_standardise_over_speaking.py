"""F9 (2026-12-07): standardise's `over` option. "all" (the default) is today's rule; "speaking" takes the mean over
the past values the strategy spoke on: not 0, recorded on bars of the component's own regime."""
import json

import numpy as np
import pandas as pd
import pytest

from strategies.registry import apply_transform_pipeline, standardise_param_errors
from strategies.strategy_base import MarketRegime
from strategies.strategy_engine import ConfigDrivenStrategyEngine
from strategies.main_strategy import AdvancedStrategy


def _std(over=None, window=4, min_periods=2):
    p = {"window": window, "min_periods": min_periods}
    if over is not None:
        p["over"] = over
    return [{"op": "standardise", "params": p}]


def test_over_is_validated():
    assert standardise_param_errors({"window": 4, "min_periods": 2}) == []
    assert standardise_param_errors({"window": 4, "min_periods": 2, "over": "all"}) == []
    assert standardise_param_errors({"window": 4, "min_periods": 2, "over": "speaking"}) == []
    assert standardise_param_errors({"window": 4, "min_periods": 2, "over": "nonzero"})


def test_default_and_all_are_the_same():
    h = pd.Series([0.0, 2.0, 0.0, 0.0, 4.0, 3.0])
    assert apply_transform_pipeline(h, _std(), None) == apply_transform_pipeline(h, _std("all"), None)
    # all: mean |.| of the 4 values before the last = (0 + 0 + 0 + 4) / 4 = 1 -> 10 x 3 / 1 = 30, capped at 20
    assert apply_transform_pipeline(h, _std(), None) == 20.0


def test_speaking_skips_zeros_on_a_plain_history():
    h = pd.Series([0.0, 2.0, 0.0, 0.0, 4.0, 3.0])
    # the past values not 0: 2 and 4, mean 3 -> 10 x 3 / 3 = 10
    assert apply_transform_pipeline(h, _std("speaking"), None) == pytest.approx(10.0)
    # fewer than min_periods past values not 0 -> 0
    assert apply_transform_pipeline(pd.Series([0.0, 0.0, 5.0, 0.0, 3.0]), _std("speaking"), None) == 0.0


def _closes():
    """Runs of rises of lengths 1 to 5, each broken by one fall: the run count is 1 to 5 on the falling bars."""
    c = [100.0]
    for k in [1, 2, 3, 4, 1, 3, 2, 5] * 6:
        c += [c[-1] + 1 + i for i in range(k)]
        c.append(c[-1] - 0.5)
    return c


CLOSES = _closes()


def _cfg(over):
    return {"regimes": {
        "trending": {"components": [{
            "id": "run", "class": "strategies.strategy_components.PriorDownRunOnUpCloseComponent",
            "params": {"max_bars": 30, "form": "count", "side": "up"}, "weight": 1.0,
            "transforms": _std(over, window=4, min_periods=2)}]},
        "mean_reversion": None, "chop": None, "unknown": None}}


def _bars(n):
    c = np.array(CLOSES[:n], float)
    return pd.DataFrame({"timestamp": pd.date_range("2024-01-01", periods=n, freq="4h"), "open": c, "high": c,
                         "low": c, "close": c, "volume": 1.0})


def _run(eng, regime_of):
    """Feed every bar; regime_of(raw run) gives the bar's regime; return (raw, forecast) per bar once ready."""
    out = []
    df = _bars(len(CLOSES))
    for i in range(33, len(CLOSES) + 1):
        w = df.iloc[:i]
        comp = eng._components["trending"]["run"]
        comp.update(w)
        reg = regime_of(comp.raw_value())
        eng.update(w, reg) if eng.needs_regime_at_update else eng.update(w)
        f, _ = eng.forecast(reg)
        out.append((eng._history["trending"]["run"][-1], reg, f))
    return out


def test_engine_option_off_needs_no_regime_and_matches_all():
    a, b = ConfigDrivenStrategyEngine(_cfg(None)), ConfigDrivenStrategyEngine(_cfg("all"))
    assert not a.needs_regime_at_update and not b.needs_regime_at_update
    rule = lambda r: MarketRegime.TRENDING if r >= 2 else MarketRegime.UNKNOWN
    assert _run(a, rule) == _run(b, rule)


def test_engine_speaking_uses_only_values_of_its_regime_not_zero():
    eng = ConfigDrivenStrategyEngine(_cfg("speaking"))
    assert eng.needs_regime_at_update
    rule = lambda r: MarketRegime.TRENDING if r >= 2 else MarketRegime.UNKNOWN
    rows = _run(eng, rule)
    spoken = []
    for raw, reg, f in rows:
        if reg is MarketRegime.TRENDING:
            past = spoken[-4:]
            want = 0.0 if len(past) < 2 else float(np.clip(10 * raw / np.mean(np.abs(past)), -20, 20))
            assert f == pytest.approx(want)
            if raw != 0:
                spoken.append(raw)
        else:
            assert f == 0.0                       # a regime with no strategy is flat
    assert len(spoken) >= 3                        # the fixture speaks enough to test something
    # a value of 1 (a run of 1, regime unknown) never enters the speaking history
    assert all(v >= 2 for v in eng._speak["trending"]["run"])


def test_reset_history_clears_the_speaking_history():
    eng = ConfigDrivenStrategyEngine(_cfg("speaking"))
    _run(eng, lambda r: MarketRegime.TRENDING if r >= 1 else MarketRegime.UNKNOWN)
    assert len(eng._speak["trending"]["run"]) > 0
    eng.reset_history()
    assert len(eng._speak["trending"]["run"]) == 0


def _strategy_config(tmp_path, over):
    cfg = {"regime_detector": {"mode": "threshold_rules",
                               "components": [{"id": "uprun", "class": "strategies.strategy_components.PriorDownRunOnUpCloseComponent",
                                               "params": {"max_bars": 30, "form": "count", "side": "up"}}],
                               "vetoes": [], "rules": [{"regime": "trending", "any_of": [[{"id": "uprun", "op": "gte", "value": 2}]]}],
                               "default_regime": "unknown"},
           "strategies": _cfg(over)}
    p = tmp_path / f"cfg_{over}.json"
    p.write_text(json.dumps(cfg))
    return str(p)


def test_advanced_strategy_records_speaking_bars_at_update_time(tmp_path):
    """Warm-up bars call update() only: the speaking history must fill there too (the regime classified at update)."""
    s = AdvancedStrategy(config_path=_strategy_config(tmp_path, "speaking"))
    df = _bars(len(CLOSES))
    for i in range(1, len(CLOSES) + 1):
        s.update(df.iloc[i - 1:i])               # update only, as a warm-up bar
    sp = s.strategy_engine._speak["trending"]["run"]
    assert len(sp) > 0 and all(v >= 2 for v in sp)


def test_advanced_strategy_option_off_does_not_classify_at_update(tmp_path):
    s = AdvancedStrategy(config_path=_strategy_config(tmp_path, None))
    df = _bars(len(CLOSES))
    for i in range(1, len(CLOSES) + 1):
        s.update(df.iloc[i - 1:i])
        assert s._regime_classification is None   # today's path: no classify() in update()
